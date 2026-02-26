import csv

output_path = "rgie_rules_import.csv"

with open(output_path, mode="w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)
    writer.writerow([
        "rule_id",
        "article_code",
        "severity",
        "weight",
        "message",
        "when_clause",
        "active"
    ])

    for i in range(100):
        writer.writerow([
            f"RGIE-AUTO-{i+1}",
            f"4.{i+1}",
            "CRITICAL" if i % 3 == 0 else "MAJOR" if i % 3 == 1 else "MINOR",
            10 if i % 3 == 0 else 6 if i % 3 == 1 else 3,
            f"Règle automatique numéro {i+1}",
            f"condition_{i+1}",
            True
        ])

print("CSV généré.")