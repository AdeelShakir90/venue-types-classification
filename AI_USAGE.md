# AI usage

## 2026-12-23 — Repository setup

Group 13 asked OpenAI Codex to organize the TU Wien Machine Learning 2026W Exercise 2 project and supplied the notebook headings. The request limited assistance to non-essential setup and excluded solution code and experimental findings.

Codex initialized local Git, created the folders and placeholders, wrote the README and this disclosure, specified Jupyter Notebook in requirements.txt, configured Git exclusions, and formatted the supplied headings as Markdown cells. It checked the notebook structure and Git exclusions.

Codex consulted the opening of the [reference README](https://github.com/MadiyarSE/telco-churn-classification) for context. It did not copy experiments or results, access competition data, select models, train or evaluate classifiers, generate predictions, or write conclusions.

Record any future permitted assistance here with the date, tool, request, affected files, and how the group reviewed the output.

## 2026-12-23 — Dataset availability check

Group 13 requested a factual inspection of the original Venue Types CSV files. OpenAI Codex checked the local repository and found only `.gitkeep` in `data/`. No CSV files were available. Codex updated this log only. No dataset inspection code or findings were produced.

## 2026-12-23 — Dataset understanding

After the three original CSVs were supplied, Group 13 asked OpenAI Codex for factual inspection only. Codex wrote and ran three pandas cells in the dataset exploration section of `venue_types.ipynb` and drafted its Markdown summary. It checked shapes, column roles and types, training class counts, missing values, duplicates, ID alignment, category differences and hour ranges. Sample submission classes were excluded from the training counts.

Codex added pandas 2.3.3 to `requirements.txt` and verified the saved cells in order with Python in a local virtual environment. The CSVs were read without modification. No preprocessing decisions, classifier training, tuning, evaluation or predictions were made. The student reviewed and approved the AI-generated inspection code and factual summary on 2026-12-23.
