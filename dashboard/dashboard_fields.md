# Dashboard Fields

## Core Data Sources
- `data/processed/clean_orders.csv`: valid operational records for reporting.
- `data/processed/invalid_orders.csv`: rejected records for exception analysis.
- `data/processed/quality_summary.csv`: KPI summary for scorecards.
- `data/processed/pipeline_log.csv`: run-level metrics for operational monitoring.

## Recommended Dashboard Measures
- `Total Records`: value where `metric = total_records`
- `Valid Records`: value where `metric = valid_records`
- `Invalid Records`: value where `metric = invalid_records`
- `Success Rate %`: value where `metric = success_rate_pct`
- `Duplicate Record IDs`: value where `metric = duplicate_record_ids`
- `Invalid Email Count`: value where `metric = invalid_email`
- `Invalid Status Count`: value where `metric = invalid_status`
- `Runtime Seconds`: `runtime_seconds` from `pipeline_log.csv`

## Useful Breakdown Dimensions
- `source_system`
- `country`
- `product`
- `status`
- `input_file`

## Recruiter Story
This dashboard should answer three questions quickly:
- How much data arrived today?
- How much of it is trustworthy enough for reporting?
- Which issue types or source systems need follow-up?
