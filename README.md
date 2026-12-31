# Venue Types: Classifier Comparison

TU Wien · Machine Learning 2026W · Exercise 2 · Group 13

We compared logistic regression, k-nearest neighbors and CatBoost on four venue classes.
CatBoost led the comparison. Adding neighborhood features raised our **Kaggle public
score from 0.60588 to 0.79228**, placing Group 13 second on the public leaderboard
at the time of submission.

**Dataset** — Venue Types contains 10,573 labelled venues and 10,573 competition
test rows. Each venue has 92 numerical and 13 categorical features. We predict
`class` (1–4) and keep `ID` only for matching predictions to venues.

## Group 13 files

- [Coursework notebook](Group13_RashidShakirAlimov_VenueTypes.ipynb) follows the 67/33 Credit Risk comparison protocol. Run it from the project root to regenerate the tables and figures in `venue_results/`.
- [Venue Types report](report/Venue%20Types%20Classification.docx) covers the 67/33 study and the separate competition entry.
- [Standalone Kaggle notebook](kaggle/Group13_RashidShakirAlimov_VenueTypes_Kaggle.ipynb) reproduces the 0.79228 entry. Attach the original competition files and run all cells on CPU. It writes `/kaggle/working/submission.csv` on Kaggle or `kaggle_output/submission.csv` when run from the project root.
- [AI assistance record](AI_USAGE.md) describes the work performed.

The results below refer to the original 80/20 study and its competition extension.

## Key findings

| Model and selected setting | CV macro-F1 | Holdout macro-F1 | Holdout accuracy | Fit time |
|---|---:|---:|---:|---:|
| Logistic regression (C = 10) | 0.5842 | 0.5715 | 60.28% | 0.52 s |
| k-NN (k = 21) | 0.4484 | 0.4414 | 51.02% | 0.07 s |
| CatBoost (depth 8, rate 0.1, 150 trees) | **0.6097** | **0.6035** | **63.31%** | 15.06 s |

- **CatBoost led on all 10 additional splits.** Its mean macro-F1 was 0.6031,
  compared with 0.5741 for logistic regression and 0.4497 for k-NN.
- **Scaling helped k-NN most.** At k = 21, standardization raised CV macro-F1
  from 0.3336 to 0.4484. CatBoost scores stayed the same across both scales.
- **Logistic regression trained much faster.** It took about half a second to fit
  and finished 0.032 macro-F1 behind CatBoost on the holdout.
- **Class 4 was difficult.** CatBoost identified only 151 of 328 class 4 venues
  on the holdout, a recall of 46.0%.

## Methodology

- Reserve a stratified 20% holdout with seed 42. Compare 30 configurations on
  the same five stratified folds of the remaining 8,458 rows.
- Fit median imputation, optional standardization and one-hot encoding inside
  each training fold. Retain explicit `unknown` values and tolerate unseen categories.
  Opening and closing hours are missing together in 5,767 labelled rows.
- Vary C, neighbor count, tree depth and learning rate. Select by mean macro-F1
  to give each class equal weight. Also report accuracy, macro precision and macro recall.
- Keep settings fixed for ten repeated stratified holdouts. Measure fit and
  prediction times at five training sizes from 10% to 100%. The table reports
  median fit time over three runs on 8,458 rows, including preprocessing.

## Kaggle extension

The [competition script](experiments/kaggle.py) compares venue counts within
100 and 500 metres across venues with similar transit distances and amenities.
Only training rows supply reference labels, and each row excludes itself.
The mapping of classes 1–4 to restaurant, cafe, fast food and bar/pub counts
is a modelling assumption.

| CatBoost configuration | Mean CV macro-F1 | Mean CV accuracy |
|---|---:|---:|
| Original notebook | 0.60965 | 0.63951 |
| Neighborhood comparison | 0.73771 | 0.75077 |
| Additional count features | 0.75835 | 0.76898 |
| Class frequency adjustment | **0.76225** | **0.77170** |

The final model used depth 6, a learning rate of 0.1 and 350 trees. We divided
each class probability by its training frequency raised to a power. Of the five
powers tested (0, 0.15, 0.30, 0.45 and 0.60), **0.45** scored highest.

The extension reached **0.76218 macro-F1** and **77.31% accuracy** on the
previously used holdout. The Kaggle public score is a separate measurement
on approximately half the competition test data. The private ranking may differ.

## Figures

```mermaid
xychart-beta
    title "Mean five-fold macro-F1 by classifier"
    x-axis ["Logistic regression", "k-NN", "CatBoost", "CatBoost extension"]
    y-axis "Macro-F1" 0 --> 1
    bar [0.58422, 0.44843, 0.60965, 0.76225]
```

The following figures come directly from the [notebook](venue_types.ipynb) and cover the original three-classifier comparison.

### Scaling and hyperparameter sensitivity

![Mean cross-validation macro-F1 with and without scaling as C, neighbor count, tree depth and learning rate vary](figures/sensitivity.png)

### Holdout confusion matrices

![Actual versus predicted classes for logistic regression, k-NN and CatBoost on 2,115 holdout rows](figures/confusion.png)

### Runtime by training set size

![Median fit and prediction times for all three classifiers as training size increases from 845 to 8,458 rows](figures/runtime.png)

## Repository structure

```text
venue_types.ipynb       # Classifier comparison, results and figures
experiments/kaggle.py   # Neighborhood features, validation and final predictions
figures/                # PNGs extracted from the notebook
report/Venue_Types.doc  # One-page Word report
requirements.txt        # Pinned Python dependencies
data/                   # Local competition files
```

## Run it

Place the original `VenueTypesID.shuf.lrn.csv`, `VenueTypesID.shuf.tes.csv`
and `VenueTypesID.shuf.sol.ex.csv` in `data/`. From the project root in
PowerShell, use Python 3.12.16 and run the following commands.

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m notebook venue_types.ipynb
```

Run the notebook in order to reproduce the comparison and baseline
`submission.csv`. To validate the extension and generate the improved
**`experiments/submission.csv`**, run these commands from the project root.

```powershell
.\.venv\Scripts\python.exe experiments/kaggle.py --validate
.\.venv\Scripts\python.exe experiments/kaggle.py
```

Neither command uploads predictions. The datasets, both submission files and
the virtual environment stay outside Git. See the [original two-page report](report/Venue_Types.doc)
for a summary.

