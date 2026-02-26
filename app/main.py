from fastapi import FastAPI
from dataclasses import asdict
from app.db.load_rules import load_rules
from app.engine.evaluator import evaluate

app = FastAPI()


@app.post("/evaluate")
def evaluate_panel(panel: dict):
    rules = load_rules()
    result = evaluate(panel, rules)
    return asdict(result)
