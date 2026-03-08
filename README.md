# Regulatory Rule Engine

**Repository description:** FastAPI-based compliance engine that evaluates structured records against machine-readable rules and returns flags plus explanations.

## Overview
Regulatory Rule Engine is a starter portfolio project for structured compliance automation. It turns declarative JSON rules into executable validation checks against records stored in CSV or JSON format.

The repository demonstrates:
- machine-readable policy logic
- reproducible record evaluation
- API-first architecture
- explainable compliance outputs

## Features
- Rule execution from JSON configuration
- Sample records included
- API endpoints for:
  - health check
  - list rules
  - evaluate one record
  - evaluate all bundled sample records
- Rule result payloads with triggered conditions and explanations

## Quick start

```bash
python -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
uvicorn api.main:app --reload
```

Open the API docs at:
`http://127.0.0.1:8000/docs`

## Project structure

```text
regulatory-rule-engine/
├── api/
│   └── main.py
├── engine/
│   └── rule_evaluator.py
├── rules/
│   └── compliance_rules.json
├── data/
│   └── sample_records.json
├── tests/
│   └── test_engine.py
├── requirements.txt
└── README.md
```

## Example use
Submit a JSON record such as:

```json
{
  "entity_name": "Atlas Ventures",
  "ownership_percentage": 30,
  "country": "US",
  "beneficial_owner_verified": false,
  "sanctions_screening_status": "clear",
  "annual_revenue": 250000
}
```

The engine will return triggered flags and an overall pass/fail style summary.

## Notes
This starter uses safe comparison operators only. Future upgrades could add:
- policy versions
- rule grouping
- severity weights
- approval workflows
- evidence attachments
- dashboarding
