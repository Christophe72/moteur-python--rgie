from dataclasses import dataclass
from typing import List


@dataclass
class Violation:
    rule_id: str
    article_code: str
    severity: str
    weight: int
    message: str


@dataclass
class InspectionResult:
    conforme: bool
    inspection_status: str
    score: int
    violations: List[Violation]
