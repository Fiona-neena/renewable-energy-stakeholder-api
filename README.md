# Data Quality Monitoring & ETL Operations Dashboard

## Recruiter Snapshot
This project demonstrates how a Data Operations Analyst can turn messy operational order files into dashboard-ready outputs. The pipeline loads CSV data from multiple source systems, applies data quality rules, separates valid and invalid records, and produces KPI-friendly summaries for Power BI or Excel.

Key skills shown in this repository:
- ETL workflow design with Python and pandas
- Data quality validation and exception handling
- KPI logging for operational monitoring
- SQL-based quality analysis
- Portfolio-friendly documentation and reproducible setup

## Business Impact
- Prevents unreliable operational data from reaching downstream reporting by validating records before they are published.
- Preserves invalid rows for follow-up instead of dropping them silently, which makes issue triage easier for data and operations teams.
- Produces clean outputs, exception files, KPI summaries, and pipeline logs that are ready for dashboarding and recruiter review.

## Business Scenario
A company receives daily order data from multiple operational systems. The files can contain duplicate record IDs, invalid dates, missing emails, invalid quantities, bad prices, and unsupported statuses. The goal is to build a lightweight pipeline that catches those issues early and creates consistent outputs for reporting and monitoring.

## Repository Structure
```text
data-quality-etl-dashboard/
|-- AGENTS.md
|-- README.md
|-- requirements.txt
|-- dashboard/
|   `-- dashboard_fields.md
|-- data/
|   |-- processed/
|   |   `-- .gitkeep
|   `-- raw/
|       |-- orders_source_a.csv
|       `-- orders_source_b.csv
|-- screenshots/
|   |-- dashboard-overview.png
|   `-- dashboard-placeholder.svg
|-- scripts/
|   |-- __init__.py
|   |-- run_etl.py
|   `-- setup_check.py
|-- sql/
|   `-- quality_checks.sql
`-- tests/
    `-- test_run_etl.py
```

## Dashboard Overview
The repository now includes an interim dashboard preview based on the processed ETL outputs. You can replace it later with a Power BI export saved to the same `screenshots/dashboard-overview.png` path.

![Dashboard overview](screenshots/dashboard-overview.png)

Suggested caption for recruiters:
`Pipeline overview showing valid vs invalid records, validation issues, source volume, and runtime.`

## Inputs
Each raw CSV contains these fields:

| Column | Description |
| --- | --- |
| `record_id` | Unique order identifier |
| `order_date` | Order creation date |
| `customer_email` | Customer contact email |
| `country` | Order country |
| `product` | Product name |
| `quantity` | Units ordered |
| `unit_price` | Unit selling price |
| `status` | Operational order status |
| `source_system` | Upstream system that sent the record |

## Data Quality Rules
The ETL pipeline treats a record as valid only when all checks pass:
- `record_id` is present
- `record_id` values are normalized before duplicate checks so mixed formats like `1002` and `1002.0` are treated as the same ID
- `order_date` is a valid date
- `customer_email` matches a simple email pattern
- `quantity` is greater than `0`
- `unit_price` is greater than `0`
- `status` is one of `pending`, `processed`, `shipped`, or `cancelled`
- `record_id` is not duplicated across the batch

## Outputs
Running the pipeline creates these files in `data/processed/`:

| File | Purpose |
| --- | --- |
| `clean_orders.csv` | Records that passed all validation rules |
| `invalid_orders.csv` | Records rejected by one or more rules |
| `quality_summary.csv` | KPI-style summary of validation results |
| `pipeline_log.csv` | Pipeline run metadata including timestamp and runtime |

The output structure is intentionally simple so the files can be connected directly to a dashboard.

## Quick Start
Use Python `3.11`, `3.12`, or `3.13` for the smoothest install path. During setup on this machine, `Python 3.14.3` could not resolve a compatible `pandas` package, so this repository now treats `3.11-3.13` as the supported range.

1. Create a virtual environment:

   ```bash
   python -m venv .venv
   ```

2. Activate it:

   Windows:
   ```bash
   .venv\Scripts\activate
   ```

   macOS or Linux:
   ```bash
   source .venv/bin/activate
   ```

3. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

4. Run the setup check:

   ```bash
   python scripts/setup_check.py
   ```

5. Run the ETL pipeline:

   ```bash
   python scripts/run_etl.py
   ```

6. Run the tests:

   ```bash
   python -m unittest discover -s tests -v
   ```

## Recruiter-Friendly Talking Points
- The ETL script keeps raw inputs separate from generated outputs, which mirrors a real operational workflow.
- Record IDs are normalized before validation, so identifiers stay presentation-ready and duplicate checks remain reliable across mixed source files.
- Invalid records are preserved instead of dropped silently, making issue triage and monitoring easier.
- The pipeline log records a timezone-aware UTC timestamp and runtime so dashboards can track operational performance over time.
- The SQL file shows how the same quality checks can be translated for warehouse or database analysis.

## Suggested Dashboard Pages
1. Pipeline Overview: total records, valid records, invalid records, success rate, runtime trend.
2. Data Quality Breakdown: duplicates, missing IDs, invalid emails, invalid dates, invalid quantities, invalid prices, invalid statuses.
3. Source System Performance: records by source system, invalid rate by source, top countries, top products.
4. Exceptions Queue: invalid records by error type and the oldest unresolved issue date.

## Data Dictionary
The dashboard-ready fields and recommended KPI definitions are documented in `dashboard/dashboard_fields.md`.

## SQL Checks
Example SQL quality checks live in `sql/quality_checks.sql` and can be adapted for a warehouse table named `orders`.

## What I Would Build Next
- Add a simple error-reason column so invalid records can be grouped by the exact rule that failed.
- Store daily pipeline runs historically to make dashboard trends more realistic over time.
- Add a lightweight automated report or alert when invalid-record rates rise above a threshold.

## Codex Workflow
This repo is set up to work well with Codex:
- `AGENTS.md` gives the coding agent project-specific rules.
- The folder layout is consistent with the ETL pipeline paths.
- The setup check and tests make it easy for Codex to verify changes safely.

Useful prompts to start with:
- `Review this repository and improve it for a Data Operations Analyst portfolio project.`
- `Add a dashboard screenshot section and improve the README for recruiters.`
- `Refactor the ETL script for readability without changing outputs.`
- `Create one more dashboard page idea that strengthens the operations story.`
