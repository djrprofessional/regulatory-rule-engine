from __future__ import annotations

import json
from pathlib import Path
from typing import Any, Dict, List


def load_rules(path: str | Path) -> List[Dict[str, Any]]:
    return json.loads(Path(path).read_text(encoding="utf-8"))


def _compare(left: Any, operator: str, right: Any) -> bool:
    if operator == ">":
        return left > right
    if operator == ">=":
        return left >= right
    if operator == "<":
        return left < right
    if operator == "<=":
        return left <= right
    if operator == "==":
        return left == right
    if operator == "!=":
        return left != right
    if operator == "in":
        return left in right
    raise ValueError(f"Unsupported operator: {operator}")


def evaluate_record(record: Dict[str, Any], rules: List[Dict[str, Any]]) -> Dict[str, Any]:
    triggered = []

    for rule in rules:
        field = rule["field"]
        operator = rule["operator"]
        target = rule["value"]
        actual = record.get(field)

        if _compare(actual, operator, target):
            triggered.append(
                {
                    "rule_name": rule["rule_name"],
                    "severity": rule["severity"],
                    "message": rule["message"],
                    "field": field,
                    "actual_value": actual,
                    "operator": operator,
                    "target_value": target,
                }
            )

    return {
        "entity_name": record.get("entity_name"),
        "passed": len(triggered) == 0,
        "trigger_count": len(triggered),
        "triggered_rules": triggered,
    }
