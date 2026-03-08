from engine.rule_evaluator import evaluate_record


def test_rule_trigger() -> None:
    rules = [
        {
            "rule_name": "ownership_threshold",
            "field": "ownership_percentage",
            "operator": ">",
            "value": 25,
            "severity": "medium",
            "message": "Enhanced review required.",
        }
    ]
    record = {"entity_name": "Demo", "ownership_percentage": 40}
    result = evaluate_record(record, rules)
    assert result["trigger_count"] == 1
