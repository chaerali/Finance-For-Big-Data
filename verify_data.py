"""Verify the principal local datasets for the Finance For Big Data project."""

from pathlib import Path

ROOT = Path(__file__).resolve().parent
HACKATON = ROOT / "HACKATON"

required = [
    HACKATON / "EU_filled.csv",
    HACKATON / "US_filled.csv",
    HACKATON / "Europe_3_Factors_Daily.xlsx",
    HACKATON / "North_America_3_Factors_Daily.xlsx",
    HACKATON / "banks_info.xlsx",
    HACKATON / "final_df.csv",
]
required.extend(HACKATON / f"{year}_data_sigwatch.csv" for year in range(2010, 2019))
required.extend(ROOT / name for name in (
    "Data_PCLab1_Stock.csv",
    "Data_PCLab3_Twitter_Stock_Sentiment.csv",
    "Data_PCLab4_Stock_Price.csv",
    "Data_PCLab4_Stock_Volume.csv",
))

missing = [path for path in required if not path.is_file()]
for path in required:
    print(("FOUND" if path.is_file() else "MISSING") + ": " + path.relative_to(ROOT).as_posix())

if missing:
    raise SystemExit("Missing principal project data. Restore the listed files or regenerate them from the source notebooks.")
