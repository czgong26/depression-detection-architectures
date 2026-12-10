"""Build daic_woz_labels_clean.csv from the official DAIC-WOZ split files.

Run inside the folder holding train_split_Depression_AVEC2017.csv, dev_split_Depression_AVEC2017.csv
and full_test_split.csv. Relabels as depressed any participant with PHQ-8 >= 10.
"""
import csv
from collections import Counter
def load(f): return list(csv.DictReader(open(f, encoding="utf-8-sig")))
notes_for = {}  # optional free-text notes per participant
rows = []
for split, f, b, s in [("train", "train_split_Depression_AVEC2017.csv", "PHQ8_Binary", "PHQ8_Score"),
                       ("dev", "dev_split_Depression_AVEC2017.csv", "PHQ8_Binary", "PHQ8_Score"),
                       ("test", "full_test_split.csv", "PHQ_Binary", "PHQ_Score")]:
    for r in load(f):
        pid, score = int(r["Participant_ID"]), int(r[s])
        rows.append({"Participant_ID": pid, "split": split,
                     "gender": "female" if r["Gender"].strip() == "0" else "male",
                     "PHQ8_Score": score, "PHQ8_Binary_official": int(r[b]),
                     "PHQ8_Binary": int(score >= 10), "notes": notes_for.get(pid, "")})
rows.sort(key=lambda r: r["Participant_ID"])
with open("daic_woz_labels_clean.csv", "w", newline="") as fh:
    w = csv.DictWriter(fh, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
print(len(rows), "participants")
print("depressed by split:", dict(Counter(r["split"] for r in rows if r["PHQ8_Binary"])))
print("relabeled:", [r["Participant_ID"] for r in rows if r["PHQ8_Binary"] != r["PHQ8_Binary_official"]])
