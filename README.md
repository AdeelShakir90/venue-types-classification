# Venue Types Classification

TU Wien Machine Learning 2026W · Exercise 2 · Group 13

This project will compare classifiers on the Venue Types Kaggle dataset. The notebook outlines data exploration, preprocessing, holdout and cross-validation evaluation, hyperparameter and preprocessing comparisons, runtime analysis, and Kaggle submission.

The notebook contains the verified dataset inspection. Group 13 will implement the experiments and write the conclusions.

## Working protocol (pending group confirmation)

Compare Logistic Regression, k-NN and CatBoost on the same splits. Use seed 42 and record library versions. The design draws on [Madiyar's](https://github.com/MadiyarSE/telco-churn-classification) and [Hamza's](https://github.com/Hamza12332272/credit-risk-classification) experiments.

1. Reserve a stratified 20% holdout. Use stratified five-fold cross-validation on the other 80% to compare settings. Keep the Kaggle test data separate.
2. Exclude `ID` and predict the four values of `class`. Fit all preprocessing inside scikit-learn pipelines on each training fold only. For the 92 numerical features, consider median imputation for missing opening and closing hours. For the 13 categorical features, retain literal `unknown` values and use one-hot encoding that tolerates unseen categories.
3. Rank settings by mean cross-validation macro-F1, which gives each class equal weight. Also report accuracy, macro precision and macro recall. Vary one parameter at a time (Logistic Regression C, k-NN neighbor count, CatBoost depth or learning rate). Compare scaled and unscaled numerical features with other settings fixed.
4. Freeze each classifier's settings, refit on the 80% training portion and compare holdout scores with cross-validation scores. Then run ten additional stratified 80/20 splits of the labelled data using one seeded sequence shared across classifiers. Report mean and standard deviation for stability only. Do not retune.
5. Measure pipeline fit time on identical training subsets of increasing size. Save comparison tables in `results/` and plots in `figures/`.

## Open the notebook

Use Python 3.12. From the repository root in Windows PowerShell, run the following commands.

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m notebook venue_types.ipynb
```

Before running the inspection cells, download the competition files from Kaggle and extract them into `data/`. Keep the original filenames and use paths relative to the repository root.

Save plots in `figures/` and evaluation summaries in `results/`. As the notebook develops, record additional package versions in `requirements.txt`. To check reproducibility, restart the kernel and run all cells in order.

See [AI usage](AI_USAGE.md) for the scope of AI assistance.
