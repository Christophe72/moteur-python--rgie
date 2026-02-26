from dataclasses import asdict
from engine.rule_engine import evaluate_domestic_v1


sample = {
    "annee_installation": 1975,
    "salle_bain_present": True,
    "diff_300ma_present": True,
    "diff_30ma_present": False,
    "prise_terre_ok": True,
    "liaison_equipotentielle_sdb_ok": False,
    "schema_unifilaire_present": True,
}

result = evaluate_domestic_v1(sample)

print(asdict(result))