"""Evaluation of all AI components.  Run:  python -m app.ai.evaluate
Metrics are on SYNTHETIC demo data / hand-written probes; they show the pipelines work, not real-world accuracy."""
import os
os.environ.setdefault("USE_SENTENCE_TRANSFORMERS", "0")
from datetime import date

from . import complaint_model, notice_nlp, text_sim

print("== Complaint classifier (TF-IDF+LogReg, trained on synthetic demo data) ==")
print(complaint_model.train())
print("== Notice categoriser ==")
print(notice_nlp.train())
print("== Date extraction (rule-based) – hand-written probes ==")
probes = [("Event on 12 March 2027. Last date to register: 5 March 2027.", date(2027, 3, 12), date(2027, 3, 5)),
          ("Apply before April 20, 2027. Workshop scheduled on 02/05/2027.", date(2027, 5, 2), date(2027, 4, 20)),
          ("Deadline 1st June 2027; held on 15th June 2027", date(2027, 6, 15), date(2027, 6, 1))]
ok = sum(1 for t, e, d in probes if (r := notice_nlp.extract_dates(t))["event_date"] == e and r["deadline"] == d)
print(f"{ok}/{len(probes)} probes correct")
print("== Text similarity backend:", text_sim.backend())
pairs = [("black leather wallet", "dark brown wallet with cards", True), ("black leather wallet", "blue steel water bottle", False)]
for a, b, rel in pairs:
    print(f"{a!r} vs {b!r}: {text_sim.similarity(a, b):.2f} (related={rel})")
