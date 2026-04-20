import re
import sys
import time
from datetime import datetime, timezone
from pathlib import Path

import pandas as pd

BASE_DIR = Path(__file__).resolve().parents[1]
RAW_DIR = BASE_DIR / "data" / "raw"
PROCESSED_DIR = BASE_DIR / "data" / "processed"

VALID_STATUSES = {"pending", "processed", "shipped", "cancelled"}


def load_raw_files() -> pd.DataFrame:
    frames = []
    for file in sorted(RAW_DIR.glob("*.csv")):
        df = pd.read_csv(file)
        df["input_file"] = file.name
        frames.append(df)

    if not frames:
        raise FileNotFoundError("No raw CSV files found in data/raw")

    return pd.concat(frames, ignore_index=True)


def is_valid_email(value: str) -> bool:
    if pd.isna(value):
        return False

    pattern = r"^[^@\s]+@[^@\s]+\.[^@\s]+$"
    return bool(re.match(pattern, str(value).strip()))


def normalize_record_id(value: object) -> object:
    if pd.isna(value):
        return pd.NA

    text = str(value).strip()
    if not text:
        return pd.NA

    if re.fullmatch(r"\d+\.0+", text):
        return text.split(".", maxsplit=1)[0]

    return text


def validate(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()
    df["record_id"] = df["record_id"].apply(normalize_record_id).astype("string")

    df["record_id_missing"] = df["record_id"].isna()
    df["order_date_valid"] = pd.to_datetime(df["order_date"], errors="coerce").notna()
    df["email_valid"] = df["customer_email"].apply(is_valid_email)
    df["quantity_valid"] = pd.to_numeric(df["quantity"], errors="coerce").fillna(0) > 0
    df["unit_price_valid"] = pd.to_numeric(df["unit_price"], errors="coerce").fillna(0) > 0
    df["status_normalized"] = df["status"].astype(str).str.strip().str.lower()
    df["status_valid"] = df["status_normalized"].isin(VALID_STATUSES)
    df["is_duplicate_record_id"] = df["record_id"].notna() & df.duplicated(subset=["record_id"], keep=False)

    df["is_valid_record"] = (
        ~df["record_id_missing"]
        & df["order_date_valid"]
        & df["email_valid"]
        & df["quantity_valid"]
        & df["unit_price_valid"]
        & df["status_valid"]
        & ~df["is_duplicate_record_id"]
    )

    return df


def build_quality_summary(df: pd.DataFrame) -> pd.DataFrame:
    total_records = len(df)
    valid_records = int(df["is_valid_record"].sum())
    invalid_records = total_records - valid_records

    return pd.DataFrame(
        [
            {"metric": "total_records", "value": total_records},
            {"metric": "valid_records", "value": valid_records},
            {"metric": "invalid_records", "value": invalid_records},
            {"metric": "duplicate_record_ids", "value": int(df["is_duplicate_record_id"].sum())},
            {"metric": "missing_record_id", "value": int(df["record_id_missing"].sum())},
            {"metric": "invalid_order_date", "value": int((~df["order_date_valid"]).sum())},
            {"metric": "invalid_email", "value": int((~df["email_valid"]).sum())},
            {"metric": "invalid_quantity", "value": int((~df["quantity_valid"]).sum())},
            {"metric": "invalid_unit_price", "value": int((~df["unit_price_valid"]).sum())},
            {"metric": "invalid_status", "value": int((~df["status_valid"]).sum())},
            {
                "metric": "success_rate_pct",
                "value": round((valid_records / total_records) * 100, 2) if total_records else 0,
            },
        ]
    )


def build_pipeline_log(df: pd.DataFrame, runtime_seconds: float) -> pd.DataFrame:
    return pd.DataFrame(
        [
            {
                "run_timestamp": datetime.now(timezone.utc).isoformat(),
                "records_received": len(df),
                "valid_records": int(df["is_valid_record"].sum()),
                "invalid_records": int((~df["is_valid_record"]).sum()),
                "runtime_seconds": round(runtime_seconds, 3),
                "source_files": df["input_file"].nunique(),
            }
        ]
    )


def write_outputs(
    clean_df: pd.DataFrame,
    invalid_df: pd.DataFrame,
    quality_summary: pd.DataFrame,
    pipeline_log: pd.DataFrame,
) -> None:
    clean_df.to_csv(PROCESSED_DIR / "clean_orders.csv", index=False)
    invalid_df.to_csv(PROCESSED_DIR / "invalid_orders.csv", index=False)
    quality_summary.to_csv(PROCESSED_DIR / "quality_summary.csv", index=False)
    pipeline_log.to_csv(PROCESSED_DIR / "pipeline_log.csv", index=False)


def main() -> int:
    PROCESSED_DIR.mkdir(parents=True, exist_ok=True)
    start = time.perf_counter()

    try:
        raw_df = load_raw_files()
        validated_df = validate(raw_df)

        clean_df = validated_df.loc[validated_df["is_valid_record"]].copy()
        invalid_df = validated_df.loc[~validated_df["is_valid_record"]].copy()

        quality_summary = build_quality_summary(validated_df)
        pipeline_log = build_pipeline_log(validated_df, time.perf_counter() - start)
        write_outputs(clean_df, invalid_df, quality_summary, pipeline_log)
    except Exception as exc:
        print(f"ETL failed: {exc}", file=sys.stderr)
        return 1

    print("ETL completed successfully.")
    print(f"Total records: {len(validated_df)}")
    print(f"Valid records: {len(clean_df)}")
    print(f"Invalid records: {len(invalid_df)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
