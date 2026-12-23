# Venue Types Classification

TU Wien Machine Learning 2026W · Exercise 2 · Group 13

This project will compare classifiers on the Venue Types Kaggle dataset. The notebook outlines data exploration, preprocessing, holdout and cross-validation evaluation, hyperparameter and preprocessing comparisons, runtime analysis, and Kaggle submission.

The starter notebook contains headings only. Group 13 will write the experiments and conclusions.

## Open the notebook

Use Python 3.12. From the repository root in Windows PowerShell, run the following commands.

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m notebook venue_types.ipynb
```

The outline opens without data. Before running experiments, download the competition files from Kaggle and extract them into `data/`. Keep the original filenames and use paths relative to the repository root.

Save plots in `figures/` and evaluation summaries in `results/`. As the notebook develops, record additional package versions in `requirements.txt`. To check reproducibility, restart the kernel and run all cells in order.

See [AI usage](AI_USAGE.md) for the scope of AI assistance.
