import unittest
from datetime import datetime, timezone

from scripts.run_etl import (
    build_pipeline_log,
    build_quality_summary,
    load_raw_files,
    validate,
)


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


if __name__ == "__main__":
    unittest.main()
