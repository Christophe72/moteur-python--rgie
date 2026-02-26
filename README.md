# RGIE Engine Prototype

## Project structure

```text
app/
  db/
    connection.py
    load_rules.py
  engine/
    evaluator.py
    scoring.py
  models/
    inspection_model.py
  main.py
data/
  rgie_rules_import.csv
scripts/
  generate_fake_rules.py
```

## Quick start

```powershell
.venv\Scripts\python.exe scripts\generate_fake_rules.py
.venv\Scripts\python.exe app\main.py
```
