from __future__ import annotations

import json
from pathlib import Path
from typing import Any, Dict, List

from fastapi import FastAPI
from pydantic import BaseModel, Field

from engine.rule_evaluator import evaluate_record, load_rules

app = FastAPI(title="Regulatory Rule Engine", version="0.1.0")

BASE_DIR = Path(__file__).resolve().parents[1]
RULES_PATH = BASE_DIR / "rules" / "compliance_rules.json"
DATA_PATH = BASE_DIR / "data" / "sample_records.json"

RULES = load_rules(RULES_PATH)


class RecordInput(BaseModel):
    entity_name: str = Field(..., description="Name of the entity being evaluated.")
    ownership_percentage: float = 0
    country: str = "US"
    beneficial_owner_verified: bool = False
    sanctions_screening_status: str = "unknown"
    annual_revenue: float = 0


@app.get("/health")
def health() -> Dict[str, str]:
    return {"status": "ok"}


@app.get("/rules")
def list_rules() -> List[Dict[str, Any]]:
    return RULES


@app.post("/evaluate")
def evaluate(payload: RecordInput) -> Dict[str, Any]:
    return evaluate_record(payload.model_dump(), RULES)


@app.get("/evaluate-sample")
def evaluate_sample() -> Dict[str, Any]:
    records = json.loads(DATA_PATH.read_text(encoding="utf-8"))
    return {
        "results": [evaluate_record(record, RULES) for record in records]
    }
