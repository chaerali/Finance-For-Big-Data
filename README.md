# Finance For Big Data

## 1. Project Introduction and Aim

This repository contains finance coursework and a hackathon-style analysis using stock, bank, sentiment, and macro-finance data. The work includes stock-market practical assignments and an integrated project examining banks, market factors, and text-derived sentiment.

The project files demonstrate data preparation, portfolio or stock analysis, clustering or visualization, and sentiment-related modeling. The repository does not add conclusions that are not preserved in the notebooks or source data.

## 2. Data Used

Principal data areas include:

- Stock data for practical assignments: `Data_PCLab1_Stock.csv`, `Data_PCLab4_Stock_Price.csv`, and `Data_PCLab4_Stock_Volume.csv`.
- Twitter and stock-sentiment data: `Data_PCLab3_Twitter_Stock_Sentiment.csv`.
- Bank customer data: `BankCustomersData_PCLab7.csv`.
- Hackathon sentiment and Sigwatch data for 2010–2018.
- European and North American daily factor workbooks.
- Bank information and price/return/index CSV files.

The complete source inventory is under `HACKATON/`. Original `.dta` and archive files are excluded from Git to avoid redundant large uploads; reproducible CSV, Excel, and notebook inputs are retained.

## 3. Models and Methods Used

The repository contains multiple coursework notebooks rather than one single final model. The notebooks and project files use combinations of:

- Data cleaning and exploratory visualization.
- Stock and return analysis.
- Sentiment preparation and sentiment-model outputs.
- Clustering and factor/model comparisons.
- Econometric and predictive analysis implemented in the individual practical notebooks.

The final scope and exact model chosen in each notebook should be taken from the notebook’s own code and markdown rather than inferred across duplicate drafts.

## 4. Project Conclusions

Because this repository contains several drafts and practical assignments, it should be read as a collection of analyses rather than a single consolidated report.

The submitted or final notebooks, including `PCLAB_FINALE.ipynb` and the main Hackathon notebook, contain the project-specific results and visual conclusions. Numerical conclusions should be verified in those notebooks rather than reconstructed from filenames or intermediate CSV files.

## Running Locally

1. Install dependencies: `python -m pip install -r requirements.txt`
2. Verify the principal datasets: `python verify_data.py`
3. Open `PCLAB_FINALE.ipynb` for the combined practical work or `Hackaton.ipynb` for the hackathon analysis.

Several notebooks contain historical absolute Windows or macOS paths. Relative paths should be used with the repository root or the notebook’s own directory as the working directory.
