# Data Quality ETL Dashboard + Renewable Energy Stakeholder API

![Python](https://img.shields.io/badge/Python-3.14-blue?style=for-the-badge&logo=python)
![FastAPI](https://img.shields.io/badge/FastAPI-Backend-009688?style=for-the-badge&logo=fastapi)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-Database-336791?style=for-the-badge&logo=postgresql)
![Pytest](https://img.shields.io/badge/Tests-Pytest-success?style=for-the-badge&logo=pytest)
![Docker](https://img.shields.io/badge/Docker-Ready-2496ED?style=for-the-badge&logo=docker)
![JWT](https://img.shields.io/badge/Auth-JWT-orange?style=for-the-badge)
![Pandas](https://img.shields.io/badge/Pandas-ETL-150458?style=for-the-badge&logo=pandas)

A portfolio project combining a Python ETL data-quality pipeline with a FastAPI backend for renewable energy stakeholder and survey follow-up management.

This repository demonstrates practical backend engineering, operational reporting workflows, explicit data validation, authentication, testing, and container-based local development.

## Live Demo

The API is deployed on Render:

[Open Live API](https://renewable-energy-stakeholder-api.onrender.com)

[Open Swagger Docs](https://renewable-energy-stakeholder-api.onrender.com/docs)

[Open ReDoc](https://renewable-energy-stakeholder-api.onrender.com/redoc)

## Features

- JWT Authentication
- FastAPI Backend
- Company CRUD APIs
- Survey Follow-Up Management
- PostgreSQL-ready architecture
- ETL validation pipeline

---

## Overview

This repository combines two complementary Python projects:

1. A **Data Quality ETL Dashboard Pipeline** for cleaning and validating operational datasets.
2. A **Renewable Energy Stakeholder API** built with FastAPI and PostgreSQL for managing companies, surveys, and outreach workflows.

Together, these projects demonstrate:

- ETL engineering
- backend API development
- authentication systems
- operational workflow design
- testing and validation
- structured Python architecture
- container-based local development

---

## Recruiter Snapshot

This project demonstrates practical software engineering and data-engineering workflows used in operational environments.

Key capabilities include:

- Python ETL pipeline design using pandas
- Explicit data-quality validation rules
- FastAPI REST API development
- SQLAlchemy ORM integration
- PostgreSQL database workflows
- JWT authentication
- Survey follow-up tracking systems
- API testing with Pytest
- Local Docker and container workflows
- Structured modular backend architecture

---

## Application Preview

Copy-Item "C:\Users\fiifi\Pictures\Screenshots\Screenshot 2026-05-15 164032.png" "C:\Users\fiifi\Desktop\PROJECTS\Data Ananlysis\screenshots\home-light.png"

Copy-Item "C:\Users\fiifi\Pictures\Screenshots\Screenshot 2026-05-15 164058.png" "C:\Users\fiifi\Desktop\PROJECTS\Data Ananlysis\screenshots\home-dark.png"

Copy-Item "C:\Users\fiifi\Pictures\Screenshots\Screenshot 2026-05-15 164146.png" "C:\Users\fiifi\Desktop\PROJECTS\Data Ananlysis\screenshots\swagger-docs.png"

Copy-Item "C:\Users\fiifi\Pictures\Screenshots\Screenshot 2026-05-15 164233.png" "C:\Users\fiifi\Desktop\PROJECTS\Data Ananlysis\screenshots\redoc-docs.png"

Copy-Item "C:\Users\fiifi\Pictures\Screenshots\Screenshot 2026-05-15 164704.png" "C:\Users\fiifi\Desktop\PROJECTS\Data Ananlysis\screenshots\backend-tests.png"

Copy-Item "C:\Users\fiifi\Pictures\Screenshots\Screenshot 2026-05-15 164617.png" "C:\Users\fiifi\Desktop\PROJECTS\Data Ananlysis\screenshots\backend-workflow.png"

## Repository Structure

```text
data-quality-etl-dashboard/
│
├── backend/
│   ├── app/
│   │   ├── api/
│   │   │   ├── routes/
│   │   │   │   ├── auth.py
│   │   │   │   ├── companies.py
│   │   │   │   └── survey_followups.py
│   │   │   ├── deps.py
│   │   │   └── router.py
│   │   ├── core/
│   │   ├── db/
│   │   ├── models/
│   │   ├── schemas/
│   │   ├── services/
│   │   └── main.py
│   ├── tests/
│   ├── Dockerfile
│   └── .env.example
│
├── dashboard/
│
├── data/
│   ├── raw/
│   ├── processed/
│   └── reference/
│
├── screenshots/
│
├── scripts/
│   ├── run_etl.py
│   └── setup_check.py
│
├── sql/
│   └── quality_checks.sql
│
├── tests/
│
├── docker-compose.yml
├── pyproject.toml
├── requirements.txt
├── README.md
└── AGENTS.md
```

---

## Renewable Energy Stakeholder Backend

The backend is designed for teams managing:

- renewable energy stakeholders
- outreach workflows
- survey follow-ups
- operational company records

The API supports authenticated operational workflows using FastAPI and PostgreSQL.

---

## Backend Features

- FastAPI REST API
- PostgreSQL-ready SQLAlchemy models
- JWT authentication
- User registration and login
- CRUD APIs for renewable energy companies
- Survey follow-up tracking
- Protected authenticated endpoints
- Container-based API and PostgreSQL setup
- Pytest API testing

---

## Core Backend Entities

### Companies

Each company record stores:

- stakeholder name
- stakeholder type
- renewable energy sector
- contact details
- country
- active or inactive status
- operational notes

### Survey Follow-Ups

Each follow-up stores:

- linked company
- survey name
- workflow status
- assignee
- due date
- last and next contact timestamps
- response received status
- notes
- audit fields

---

## API Endpoints

| Method | Endpoint | Purpose |
| --- | --- | --- |
| POST | `/api/v1/auth/register` | Register user |
| POST | `/api/v1/auth/token` | Login and receive JWT token |
| GET | `/api/v1/auth/me` | View authenticated user |
| POST | `/api/v1/companies/` | Create company |
| GET | `/api/v1/companies/` | List companies |
| GET | `/api/v1/companies/{company_id}` | Get company |
| PUT | `/api/v1/companies/{company_id}` | Update company |
| DELETE | `/api/v1/companies/{company_id}` | Delete company |
| POST | `/api/v1/survey-followups/` | Create follow-up |
| GET | `/api/v1/survey-followups/` | List follow-ups |
| GET | `/api/v1/survey-followups/{followup_id}` | Get follow-up |
| PUT | `/api/v1/survey-followups/{followup_id}` | Update follow-up |
| DELETE | `/api/v1/survey-followups/{followup_id}` | Delete follow-up |
| GET | `/health` | Health check |

---

## PostgreSQL Setup

The backend is configured for PostgreSQL using SQLAlchemy and Psycopg.

Default local database settings:

- Database: `stakeholder_db`
- User: `postgres`
- Password: `postgres`
- Port: `5432`

Update `backend/.env` if your credentials differ.

## Authentication Flow

1. Register a user:

```http
POST /api/v1/auth/register
```

1. Login:

```http
POST /api/v1/auth/token
```

1. Copy the JWT token returned by the API.

1. Use the token in authenticated requests:

```text
Authorization: Bearer <token>
```

---

## Local Backend Setup

Recommended Python versions:

- Python 3.11
- Python 3.12
- Python 3.13

Python 3.14 may work, but some packages may still be stabilizing.

---

### 1. Create Virtual Environment

#### Windows

```powershell
python -m venv .venv
.\.venv\Scripts\Activate
```

#### macOS/Linux

```bash
python -m venv .venv
source .venv/bin/activate
```

---

### 2. Install Dependencies

```powershell
pip install -r requirements.txt
```

---

### 3. Create Backend Environment File

#### Windows PowerShell

```powershell
Copy-Item backend\.env.example backend\.env
```

#### macOS/Linux 1

```bash
cp backend/.env.example backend/.env
```

---

### 4. Update Database Credentials

Edit:

```text
backend/.env
```

if your PostgreSQL credentials differ from the defaults.

---

### 5. Start Backend API

#### Docker Setup

```powershell
docker compose up --build
```

#### Local Development

```powershell
python -m uvicorn backend.app.main:app --reload
```

---

### 6. Open Swagger Documentation

```text
http://127.0.0.1:8000/docs
```

The Swagger interface allows testing of:

- authentication flows
- company CRUD operations
- survey follow-up workflows
- API validation

---

## Running The Backend

```bash
uvicorn backend.app.main:app --reload
```

## Running Backend Tests

```powershell
pytest backend/tests -v
```

The backend tests use SQLite in-memory databases for fast local execution.

---

## ETL Dashboard Pipeline

The ETL section demonstrates how messy operational order data can be:

- validated
- cleaned
- transformed
- monitored
- prepared for dashboard reporting

---

## Business Scenario

A company receives operational order data from multiple systems.

The raw files may contain:

- duplicate IDs
- invalid dates
- missing emails
- invalid quantities
- invalid prices
- unsupported workflow statuses

The ETL pipeline catches and isolates these issues before reporting.

---

## Dashboard Overview

![Dashboard overview](screenshots/dashboard-overview.png)

Suggested recruiter caption:

> Pipeline overview showing valid versus invalid records, validation issues, source volume, and runtime metrics.

---

## Data Quality Rules

A record is considered valid only if:

- `record_id` exists
- `record_id` values are normalized before duplicate checks
- `order_date` is valid
- `customer_email` matches email validation rules
- `quantity > 0`
- `unit_price > 0`
- `status` is supported
- no duplicate `record_id` exists

Allowed statuses:

- pending
- processed
- shipped
- cancelled

---

## ETL Outputs

| File | Purpose |
| --- | --- |
| `clean_orders.csv` | Valid records |
| `invalid_orders.csv` | Invalid records |
| `quality_summary.csv` | KPI summary |
| `pipeline_log.csv` | Pipeline execution metadata |

---

## Running the ETL Pipeline

### 1. Run Setup Check

```powershell
python scripts/setup_check.py
```

### 2. Run ETL Pipeline

```powershell
python scripts/run_etl.py
```

### 3. Run ETL Tests

```powershell
python -m unittest discover -s tests -v
```

---

## SQL Quality Checks

Example SQL validation checks are included in:

```text
sql/quality_checks.sql
```

These checks can be adapted for warehouse or reporting tables.

---

## Development Notes

The following development artifacts are excluded through `.gitignore`:

```text
.venv/
.env
__pycache__/
.pytest_cache/
*.pyc
*.zip
```

---

## Why This Project Works Well as a Portfolio Piece

This repository demonstrates more than notebooks or isolated scripts.

It combines:

- ETL engineering
- backend API development
- authentication systems
- operational workflows
- testing and validation
- reporting workflows
- PostgreSQL integration
- container-based deployment structure

The project structure reflects practical backend and data-engineering workflows commonly used in production environments.
