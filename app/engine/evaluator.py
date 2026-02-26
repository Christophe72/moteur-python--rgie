from typing import Any, Dict, Iterable, List

from app.engine.scoring import compute_score, compute_status
from app.models.inspection_model import InspectionResult, Violation


def _rule_is_triggered(rule: Dict[str, Any], payload: Dict[str, Any]) -> bool:
    key = rule.get("when_clause")
    if not key:
        return False
    return bool(payload.get(key, False))


def evaluate(payload: Dict[str, Any], rules: Iterable[Dict[str, Any]]) -> InspectionResult:
    violations: List[Violation] = []

    for rule in rules:
        if not rule.get("active", True):
            continue
        if _rule_is_triggered(rule, payload):
            violations.append(
                Violation(
                    rule_id=rule["rule_id"],
                    article_code=rule["article_code"],
                    severity=rule["severity"],
                    weight=int(rule["weight"]),
                    message=rule["message"],
                )
            )

    score = compute_score(violations)
    conforme, status = compute_status(violations)

    return InspectionResult(
        conforme=conforme,
        inspection_status=status,
        score=score,
        violations=violations,
    )
