# Venue Types Classification

TU Wien · Machine Learning 2026W · Exercise 2 · Group 13

Keep the three original Kaggle CSVs in `data/`. Use Python 3.12.16 and run these commands from the project folder in PowerShell.

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m notebook venue_types.ipynb
```

Run the notebook in order for the original three-classifier comparison. It writes the baseline `submission.csv`. The [one-page Word report](report/Venue_Types.doc) covers both versions.

## Kaggle extension

Group 13's public score rose from **0.60588 to 0.79228**. The second entry ranked second on the public leaderboard at submission. The private ranking may differ.

```powershell
.\.venv\Scripts\python.exe experiments/kaggle.py
```

This writes **`experiments/submission.csv`** locally. To repeat the five-fold comparison and holdout evaluation, run the same command with `--validate`. Neither command uploads anything. Both CSVs, the data and the virtual environment stay outside Git.

| CatBoost version | Mean CV macro-F1 | Mean CV accuracy |
|---|---:|---:|
| Original notebook | 0.60965 | 0.63951 |
| Neighborhood comparison | 0.73771 | 0.75077 |
| Additional count features | 0.75835 | 0.76898 |
| With class adjustment | 0.76225 | 0.77170 |

The extension compares venue counts within 100 and 500 metres using similar training rows. Only the fit partition supplies reference labels. Each row excludes itself. The assumed mapping of classes 1–4 to restaurant, cafe, fast food and bar/pub counts is a modelling hypothesis.

We divided class probabilities by training frequencies raised to powers 0, 0.15, 0.30, 0.45 and 0.60. The best setting (0.45) achieved 0.76218 macro-F1 and 0.77305 accuracy on the previously used holdout. The public Kaggle score is reported separately.

## AI assistance

OpenAI Codex assisted with setup, data inspection, experiment design, implementation, local execution, analysis, charts, predictions and the report. Group 13 supplied the classifiers and protocol. Codex selected the search values and preprocessing details, simplified the notebook and verified the regenerated predictions. Codex also developed and ran the Kaggle extension, consolidated the code and verified the regenerated CSV against the submitted file.

Method references include [Madiyar's project](https://github.com/MadiyarSE/telco-churn-classification) and [Hamza's project](https://github.com/Hamza12332272/credit-risk-classification).
