"""
fetch_data.py — Week 8 project
Fetch COVID-19 country data, tidy it, and save it to DATA/raw.csv.

Run from the CST1510_CW2 project folder:
    python fetch_data.py
"""

from pathlib import Path

import pandas as pd
import requests

URL = "https://disease.sh/v3/covid-19/countries"
PARAMS = {}
RECORDS_KEY = None
RENAME = {}
KEEP = [
    "country", "continent", "cases", "deaths",
    "recovered", "tests", "population", "active",
]
MUST_HAVE = ["cases", "continent"]
RAW_FILE = Path(__file__).parent / "DATA" / "raw.csv"


def get_data(url, params):
    """Request API data and return parsed JSON; return None on request failure."""
    try:
        response = requests.get(url, params=params, timeout=15)
        response.raise_for_status()
        return response.json()
    except requests.RequestException as error:
        print("Could not get the data:", error)
        return None


def make_table(data, records_key):
    """Convert the API's list of records (or keyed list) into a DataFrame."""
    records = data[records_key] if records_key else data
    return pd.json_normalize(records, sep="_")


def tidy_data(df):
    """Rename columns, keep the chosen fields, and drop rows missing required values."""
    df = df.rename(columns=RENAME)
    df = df[KEEP]
    return df.dropna(subset=MUST_HAVE)


def save_data(df, path):
    """Create the destination folder and save the table as CSV."""
    path.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(path, index=False)
    print(f"Saved {len(df)} rows to {path}")


def main():
    data = get_data(URL, PARAMS)
    if data is None:
        return

    table = make_table(data, RECORDS_KEY)
    tidy = tidy_data(table)
    print(tidy.head())
    save_data(tidy, RAW_FILE)


if __name__ == "__main__":
    main()
