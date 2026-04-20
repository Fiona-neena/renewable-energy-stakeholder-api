import unittest
from datetime import datetime, timezone

import pandas as pd

from scripts.run_etl import (
    build_pipeline_log,
    build_quality_summary,
    load_raw_files,
    validate,
)


def make_record(**overrides):
    record = {
        "record_id": 1001,
        "order_date": "2026-03-01",
        "customer_email": "ama@example.com",
        "country": "Ghana",
        "product": "Laptop",
        "quantity": 2,
        "unit_price": 950,
        "status": "processed",
        "source_system": "ERP_A",
        "input_file": "orders.csv",
    }
    record.update(overrides)
    return record


class RunEtlTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.raw_df = load_raw_files()
        cls.validated_df = validate(cls.raw_df)

    def test_quality_summary_matches_expected_sample_metrics(self) -> None:
        summary = build_quality_summary(self.validated_df)
        values = dict(zip(summary["metric"], summary["value"]))

        self.assertEqual(values["total_records"], 12)
        self.assertEqual(values["valid_records"], 3)
        self.assertEqual(values["invalid_records"], 9)
        self.assertEqual(values["duplicate_record_ids"], 2)
        self.assertEqual(values["missing_record_id"], 1)
        self.assertEqual(values["invalid_order_date"], 1)
        self.assertEqual(values["invalid_email"], 2)
        self.assertEqual(values["invalid_quantity"], 1)
        self.assertEqual(values["invalid_unit_price"], 1)
        self.assertEqual(values["invalid_status"], 1)
        self.assertEqual(values["success_rate_pct"], 25.0)

    def test_pipeline_log_uses_timezone_aware_utc_timestamp(self) -> None:
        pipeline_log = build_pipeline_log(self.validated_df, 1.234)
        timestamp = pipeline_log.loc[0, "run_timestamp"]
        parsed_timestamp = datetime.fromisoformat(timestamp)

        self.assertIsNotNone(parsed_timestamp.tzinfo)
        self.assertEqual(parsed_timestamp.utcoffset(), timezone.utc.utcoffset(parsed_timestamp))
        self.assertEqual(pipeline_log.loc[0, "records_received"], 12)
        self.assertEqual(pipeline_log.loc[0, "runtime_seconds"], 1.234)

    def test_validate_normalizes_record_ids_before_duplicate_checks(self) -> None:
        df = pd.DataFrame(
            [
                make_record(record_id=1002),
                make_record(record_id=1002.0, source_system="CRM_B"),
            ]
        )

        validated = validate(df)

        self.assertEqual(validated["record_id"].tolist(), ["1002", "1002"])
        self.assertTrue(validated["is_duplicate_record_id"].all())
        self.assertFalse(validated["is_valid_record"].any())

    def test_validate_treats_blank_record_ids_as_missing(self) -> None:
        df = pd.DataFrame([make_record(record_id="  ")])

        validated = validate(df)

        self.assertTrue(validated.loc[0, "record_id_missing"])
        self.assertFalse(validated.loc[0, "is_duplicate_record_id"])
        self.assertFalse(validated.loc[0, "is_valid_record"])

    def test_validate_flags_invalid_email(self) -> None:
        df = pd.DataFrame([make_record(customer_email="not-an-email")])

        validated = validate(df)

        self.assertFalse(validated.loc[0, "email_valid"])
        self.assertFalse(validated.loc[0, "is_valid_record"])

    def test_validate_flags_non_positive_quantity(self) -> None:
        df = pd.DataFrame([make_record(quantity=0)])

        validated = validate(df)

        self.assertFalse(validated.loc[0, "quantity_valid"])
        self.assertFalse(validated.loc[0, "is_valid_record"])

    def test_validate_flags_non_positive_unit_price(self) -> None:
        df = pd.DataFrame([make_record(unit_price=-10)])

        validated = validate(df)

        self.assertFalse(validated.loc[0, "unit_price_valid"])
        self.assertFalse(validated.loc[0, "is_valid_record"])

    def test_validate_flags_invalid_status_values(self) -> None:
        df = pd.DataFrame([make_record(status="unknown")])

        validated = validate(df)

        self.assertEqual(validated.loc[0, "status_normalized"], "unknown")
        self.assertFalse(validated.loc[0, "status_valid"])
        self.assertFalse(validated.loc[0, "is_valid_record"])


if __name__ == "__main__":
    unittest.main()
