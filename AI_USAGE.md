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

## 2026-12-23 — Phase 3 planning assistance

Group 13 supplied Logistic Regression, k-NN and CatBoost and requested a review outline. OpenAI Codex consulted Madiyar's linked README and [Hamza's README](https://github.com/Hamza12332272/credit-risk-classification) and organized candidate preprocessing, validation, metric, hyperparameter, timing and reporting options in chat. At the time of this initial outline, the assignment PDF had not yet been supplied. The suggestions were provisional.

Only this disclosure was edited. Codex did not change the notebook, run experiments, generate predictions or report experimental findings. The initial outline was provisional.

### Assignment review

After the student supplied the five-page Exercise 2 PDF, Codex compared the provisional outline with the written requirements and flagged group-wide reporting obligations. The PDF asks the group to design the experiments together. Page 4 requires every group member to understand all aspects of the solution. Under the course rule communicated by the student, generative AI may be used only for non-essential work and all assistance must be fully documented. No experimental settings were finalized.

### Proposed common protocol

The student supplied the classifiers, split design, seed, metrics, pipeline requirement and comparison topics. Codex rechecked both reference READMEs, clarified the source of the AI restriction and recorded the proposal in `README.md`. Codex suggested preprocessing and parameter examples, the order of the stability check and reporting details for group review. It also corrected the notebook setup description. No experiment was implemented or run. The student reviewed and accepted this working protocol, subject to group confirmation.

### Protocol review and verification

Codex updated the approval status in the README and this log, rechecked the supplied PDF, inspected the local Python packages and verified Git exclusions for all three CSVs. Codex ran the three existing inspection cells in order using Python and checked dataset shapes, class counts, feature counts and sample ID order. No notebook edits or classification experiments were made.

## 2026-12-23 — Phase 4A environment setup

At the student's request, OpenAI Codex installed the requested packages in the existing Python 3.12.16 virtual environment, retained NumPy and pandas, and pinned the six packages and IPython kernel in `requirements.txt`. Codex checked dependencies, imports and the active Jupyter interpreter. The three existing inspection cells produced identical output before installation and in Jupyter. After a Windows shutdown error, the verification client used the Windows selector event loop for the final successful run. No notebook edits, preprocessing, training, tuning or predictions were performed. The student reviewed and approved Phase 4A. Codex verified that all seven installed versions matched the pins and that Git ignored the virtual environment and all three competition CSVs.

The student cited page 1 of the official Exercise 2 PDF for the restriction limiting generative AI to non-essential work and requiring full disclosure. Page 1 of the supplied copy requires reproducible results and documentation of library versions. Codex reviewed the rendered page and could not verify the AI clause there.

## 2026-12-23 — Phase 4B factual inspection

The student requested a read-only investigation of hours, ranges, categorical values and ID exclusion. OpenAI Codex added two inspection cells to the exploration section of `venue_types.ipynb`, validated the notebook and ran its five code cells in order. It checked the 105-column feature lists, summarized observations and listed preprocessing alternatives in chat for student review. Codex consulted the [OpenStreetMap opening hours convention](https://wiki.openstreetmap.org/wiki/Opening_hours) as a possible explanation for values above 24. The dataset-specific interpretation remains unverified.

No source values were changed. No preprocessing strategy was selected or fitted, and no models, tuning or predictions were run. The student reviewed and approved Phase 4B. Codex updated the factual summary, reran the five unchanged inspection cells in Python and saved their verified output in the notebook. The three original CSVs were unchanged.
