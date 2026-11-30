"""Complaint classification + priority prediction (TRAINED models, scikit-learn).
Input : complaint title + description (text)
Output: category, priority, confidence, suggested department.
Training data: data/complaints_demo.csv -- SYNTHETIC demo data, not real GNDEC complaints.
Because the data is template-generated, reported metrics are optimistic and only demonstrate the pipeline."""
import csv
import json
from pathlib import Path

import joblib
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, f1_score
from sklearn.model_selection import train_test_split
from sklearn.pipeline import make_pipeline

from .metrics_util import evaluate

ROOT = Path(__file__).resolve().parents[2]
DATA = ROOT / "data" / "complaints_demo.csv"
MODEL_DIR = ROOT / "instance" / "models"
DEPARTMENT_FOR_CATEGORY = {
    "Wi-Fi & Internet": "IT & Network Cell",
    "Classroom Infrastructure": "Estate & Maintenance",
    "Hostel Maintenance": "Hostel Administration",
    "Electricity": "Electrical Maintenance",
    "Water Supply": "Water & Sanitation",
    "Laboratory Equipment": "Laboratory Management",
    "Cleaning & Maintenance": "Water & Sanitation",
    "Other Infrastructure": "Estate & Maintenance",
}
_models = {}


def _pipe():
    return make_pipeline(TfidfVectorizer(ngram_range=(1, 2), sublinear_tf=True, min_df=1),
                         LogisticRegression(max_iter=1000, C=5))


def train():
    rows = list(csv.DictReader(open(DATA, encoding="utf-8")))
    X = [r["text"] for r in rows]
    metrics = {"dataset": "synthetic demo data", "n_samples": len(rows)}
    models = {}
    for target in ("category", "priority"):
        y = [r[target] for r in rows]
        metrics[target] = evaluate(_pipe, X, y)  # de-duplicated hold-out test + 5-fold CV on train part
        models[target] = _pipe().fit(X, y)  # final model fit on all demo data
    MODEL_DIR.mkdir(parents=True, exist_ok=True)
    joblib.dump(models, MODEL_DIR / "complaint_models.joblib")
    (MODEL_DIR / "complaint_metrics.json").write_text(json.dumps(metrics, indent=2))
    _models.clear()
    _models.update(models)
    return metrics


def _load():
    if not _models:
        f = MODEL_DIR / "complaint_models.joblib"
        if f.exists():
            _models.update(joblib.load(f))
        else:
            train()
    return _models


def metrics():
    f = MODEL_DIR / "complaint_metrics.json"
    if not f.exists():
        train()
    return json.loads(f.read_text())


def predict(text):
    m = _load()
    cat_p = m["category"].predict_proba([text])[0]
    cat = str(m["category"].classes_[cat_p.argmax()])
    pr_p = m["priority"].predict_proba([text])[0]
    pr = str(m["priority"].classes_[pr_p.argmax()])
    return {"category": cat, "confidence": round(float(cat_p.max()), 3), "priority": pr,
            "priority_confidence": round(float(pr_p.max()), 3),
            "department": DEPARTMENT_FOR_CATEGORY.get(cat), "demo": True}


def find_similar(text, candidates, threshold=0.45, top=3):
    """candidates: list of (id, text). Uses semantic similarity (text_sim backend)."""
    from .text_sim import rank
    if not candidates:
        return []
    sims = rank(text, [c[1] for c in candidates])
    out = [(candidates[i][0], float(s)) for i, s in enumerate(sims) if s >= threshold]
    return sorted(out, key=lambda x: -x[1])[:top]
