import csv
from pathlib import Path
from typing import Any, Dict, List


def load_rules_from_csv(path: str | Path) -> List[Dict[str, Any]]:
    csv_path = Path(path)
    rules: List[Dict[str, Any]] = []

    with csv_path.open("r", encoding="utf-8", newline="") as f:
        reader = csv.DictReader(f)
        for row in reader:
            rules.append(
                {
                    "rule_id": row["rule_id"],
                    "article_code": row["article_code"],
                    "severity": row["severity"],
                    "weight": int(row["weight"]),
                    "message": row["message"],
                    "when_clause": row["when_clause"],
                    "active": str(row["active"]).lower() in {"true", "1", "yes"},
                }
            )

    return rules


def load_rules(path: str | Path = Path("data/rgie_rules_import.csv")) -> List[Dict[str, Any]]:
    return load_rules_from_csv(path)
