# Depression Detection in Speech: Comparisons between Model Architectures

Code for the paper *Depression Detection in Speech: Comparisons between Model Architectures* (Caroline Gong, University of Pennsylvania).

We compare logistic regression, random forests, SVMs, and a transformer over interview answers on the DAIC-WOZ corpus, using learned features (speech, text, timing) and hand-crafted acoustic features (eGeMAPS). We also re-implement two published models, SpeechFormer and ECAPA-TDNN. All models are scored with the same 5-fold cross-validation × 5 seeds over 180 participants; the main metric is balanced accuracy.

The notebooks are saved **with their outputs**, so every number in the paper can be checked without re-running anything.

## Notebooks

| Notebook | What it does | Paper |
|---|---|---|
| `baseline.ipynb` | Learned features (Whisper speech, MiniLM text, timing), logistic regression, random forest, SVM, and the transformer over answers; leakage analysis; ablations | Tables 2 and 4; Section 5.2 (leakage) |
| `opensmile.ipynb` | eGeMAPS features (openSMILE) with the same four model families; smaller feature sets | Table 3; Section 5.4 (feature set) |
| `replication_speechformer.ipynb` | SpeechFormer (Chen et al., 2022), under its own protocol and under our cross-validation | Table 1 |
| `replication.ipynb` | ECAPA-TDNN with speaker disentanglement (Wang et al., 2023), under its own protocol and under our cross-validation | Table 1 |
| `clean_labels.py` | Builds the label file from the official split files (relabels PHQ-8 ≥ 10 as depressed) | Section 2 |

### Where each result comes from

- **Table 1 (published models):** `replication_speechformer.ipynb` sections 4–5; `replication.ipynb` sections 3–4.
- **Leakage (Section 5.2):** `baseline.ipynb` section 10 (single-input baselines and the question-rate table) and section 11 (leakage check).
- **Table 2 (learned features):** `baseline.ipynb` sections 11–13 (comparison cell at the end of section 13).
- **Table 3 (eGeMAPS):** `opensmile.ipynb` section 6.
- **Table 4 (ablations):** `baseline.ipynb` section 14.
- **Feature-set ablation:** `opensmile.ipynb` section 7.

Sections 6–10 of `baseline.ipynb` and section 8 of `opensmile.ipynb` were run before the question leakage was found, or are outside the scope of the paper; they are kept as a record. Results from the leakage-safe protocol are in `baseline.ipynb` sections 11–14 and `opensmile.ipynb` sections 3–7.

`results/` holds the summary tables (means ± s.d. over seeds) written by the notebooks. Per-participant predictions are not included.

## Data

DAIC-WOZ is not included and may not be redistributed. Request access from USC's Institute for Creative Technologies: <https://dcapswoz.ict.usc.edu/>.

The notebooks expect this layout (override the root with the `DATA_ROOT` environment variable):

```
/data/daic-woz/
  sessions/<id>_P/<id>_AUDIO.wav
  sessions/<id>_P/<id>_TRANSCRIPT.csv
  labels/daic_woz_labels_clean.csv     # from clean_labels.py
```

Nine interviews are excluded in the notebooks (see Section 2 of the paper), leaving 180 participants, 56 of them depressed.

## Running

Tested with Python 3.10 on a single NVIDIA GPU.

```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
jupyter lab
```

- Speech-encoder and eGeMAPS features are extracted once and cached in `~/daic_features/` (override with `FEATURE_ROOT`). The first run takes hours; later runs reuse the cache.
- Cells starting with `# LONG-RUNNING` train models and can be skipped if you only need a later section; every other cell is setup and must run.
- The SpeechFormer cross-validation takes about 6–7 hours on one GPU; the other notebooks take minutes to an hour per section once features are cached.

## Citation

```
C. Gong. Depression Detection in Speech: Comparisons between Model Architectures. University of Pennsylvania, 2026.
```
