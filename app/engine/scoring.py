from typing import Iterable

from app.models.inspection_model import Violation


def compute_score(violations: Iterable[Violation]) -> int:
    score = 100
    for violation in violations:
        score -= int(violation.weight)
    return max(0, min(100, score))


def compute_status(violations: Iterable[Violation]) -> tuple[bool, str]:
    violations_list = list(violations)

    has_critical = any(v.severity == "CRITICAL" for v in violations_list)
    has_major = any(v.severity == "MAJOR" for v in violations_list)

    if has_critical:
        return False, "ECHEC_INSPECTION"
    if has_major:
        return True, "CONFORME_AVEC_RESERVES"
    return True, "CONFORME"
