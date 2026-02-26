import csv
from pathlib import Path


def generate(path: Path, total: int = 100) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)

    with path.open("w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(
            [
                "rule_id",
                "article_code",
                "severity",
                "weight",
                "message",
                "when_clause",
                "active",
            ]
        )

        for i in range(total):
            writer.writerow(
                [
                    f"RGIE-AUTO-{i + 1}",
                    f"4.{i + 1}",
                    "CRITICAL" if i % 3 == 0 else "MAJOR" if i % 3 == 1 else "MINOR",
                    10 if i % 3 == 0 else 6 if i % 3 == 1 else 3,
                    f"Regle automatique numero {i + 1}",
                    f"condition_{i + 1}",
                    True,
                ]
            )


if __name__ == "__main__":
    generate(Path("data/rgie_rules_import.csv"))
    print("CSV generated at data/rgie_rules_import.csv")
