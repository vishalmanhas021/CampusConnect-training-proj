"""Shared, leakage-aware evaluation helpers for the text classifiers."""
from sklearn.metrics import accuracy_score, confusion_matrix, f1_score, precision_score, recall_score
from sklearn.model_selection import cross_val_score, train_test_split


def dedupe(X, y):
    """Drop exact duplicate texts (keeping the first label) so identical rows cannot land in both train and test."""
    seen, Xo, yo = set(), [], []
    for x, lab in zip(X, y):
        key = " ".join(x.lower().split())
        if key not in seen:
            seen.add(key); Xo.append(x); yo.append(lab)
    return Xo, yo


def evaluate(make_pipeline_fn, X, y, seed=42):
    """Deduplicate -> stratified 75/25 hold-out test split -> 5-fold CV on the TRAIN part only (validation)
    -> final test metrics.  Returns a JSON-serialisable dict."""
    X, y = dedupe(X, y)
    Xtr, Xte, ytr, yte = train_test_split(X, y, test_size=0.25, random_state=seed, stratify=y)
    cv = cross_val_score(make_pipeline_fn(), Xtr, ytr, cv=5, scoring="f1_macro")
    pred = make_pipeline_fn().fit(Xtr, ytr).predict(Xte)
    labels = sorted(set(y))
    return {"accuracy": round(accuracy_score(yte, pred), 3),
            "macro_precision": round(precision_score(yte, pred, average="macro", zero_division=0), 3),
            "macro_recall": round(recall_score(yte, pred, average="macro", zero_division=0), 3),
            "macro_f1": round(f1_score(yte, pred, average="macro"), 3),
            "cv_macro_f1_mean": round(float(cv.mean()), 3), "cv_macro_f1_std": round(float(cv.std()), 3),
            "train_size": len(ytr), "test_size": len(yte), "labels": labels,
            "confusion_matrix": confusion_matrix(yte, pred, labels=labels).tolist()}
