import sys
from importlib import metadata

EXPECTED_FILES = {"orders_source_a.csv", "orders_source_b.csv"}
MIN_SUPPORTED_PYTHON = (3, 11)
MAX_SUPPORTED_PYTHON = (3, 14)


def main() -> int:
    print(f"Python version: {sys.version.split()[0]}")

    if sys.version_info[:2] < MIN_SUPPORTED_PYTHON or sys.version_info[:2] >= MAX_SUPPORTED_PYTHON:
        minimum = ".".join(str(part) for part in MIN_SUPPORTED_PYTHON)
        maximum = f"{MAX_SUPPORTED_PYTHON[0]}.{MAX_SUPPORTED_PYTHON[1] - 1}"
        print(
            "Setup check failed: use Python "
            f"{minimum} through {maximum}. The current environment is not supported for pandas installation."
        )
        return 1

    try:
        pandas_version = metadata.version("pandas")
    except metadata.PackageNotFoundError:
        print("Setup check failed: pandas is not installed. Run `pip install -r requirements.txt`.")
        return 1

    print(f"Pandas version: {pandas_version}")

    from run_etl import RAW_DIR, load_raw_files, validate

    available_files = {path.name for path in RAW_DIR.glob("*.csv")}
    missing_files = sorted(EXPECTED_FILES - available_files)
    if missing_files:
        print(f"Setup check failed: missing raw files: {', '.join(missing_files)}")
        return 1

    raw_df = load_raw_files()
    validated_df = validate(raw_df)

    print(f"Raw files found: {len(available_files)}")
    print(f"Records loaded: {len(raw_df)}")
    print(f"Valid records in sample data: {int(validated_df['is_valid_record'].sum())}")
    print("Setup check passed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
