# project.py
"""
Clean minute-level market data and generate daily quality reports.
"""

import hashlib
import sys
from pathlib import Path

import numpy as np
import pandas as pd


def sha256_file(path: str | Path) -> str:
    """
    Return the SHA-256 hash of a file.
    """
    sha256 = hashlib.sha256()

    with open(path, "rb") as file:
        while True:
            block = file.read(1024 * 1024)

            if not block:
                break

            sha256.update(block)

    return sha256.hexdigest()


def load_raw(path: str | Path) -> pd.DataFrame:
    """
    Load raw minute-level market data from a CSV file.
    """
    return pd.read_csv(path)


def clean_minutes(raw: pd.DataFrame) -> tuple[pd.DataFrame, dict[str, int]]:
    """
    Clean minute data and return a data-quality report.
    """
    columns = ["Timestamp", "Open", "High", "Low", "Close", "Volume"]
    data = raw[columns].copy()

    exact_duplicates = int(data.duplicated().sum())
    data = data.drop_duplicates()

    numeric_data = data.select_dtypes(include="number")

    invalid_mask = (
        data.isna().any(axis=1)
        | np.isinf(numeric_data).any(axis=1)
        | (data[["Open", "High", "Low", "Close"]] <= 0).any(axis=1)
        | (data["Volume"] < 0)
        | (data["High"] < data["Low"])
        | (data["Open"] < data["Low"])
        | (data["Open"] > data["High"])
        | (data["Close"] < data["Low"])
        | (data["Close"] > data["High"])
    )

    invalid_rows = int(invalid_mask.sum())
    data = data.loc[~invalid_mask].copy()

    conflicting_duplicates = int(data.duplicated(
        subset="Timestamp", keep="last").sum())
    data = data.drop_duplicates(subset="Timestamp", keep="last")

    data["Timestamp"] = pd.to_datetime(
        data["Timestamp"],
        unit="s",
        utc=True,
    )
    data = data.set_index("Timestamp").sort_index()

    report = {
        "exact_duplicates": exact_duplicates,
        "invalid_rows": invalid_rows,
        "conflicting_duplicates": conflicting_duplicates,
    }

    return data, report


def to_daily(clean: pd.DataFrame) -> pd.DataFrame:
    """
    Aggregate cleaned minute data into daily UTC candles.
    """
    daily = clean.resample("1D").agg(
        {
            "Open": "first",
            "High": "max",
            "Low": "min",
            "Close": "last",
            "Volume": "sum",
        }
    )

    daily["n_minutes"] = clean["Close"].resample("1D").count()
    daily["Close"] = daily["Close"].ffill()

    return daily[["Open", "High", "Low", "Close", "Volume", "n_minutes"]]


def quality_report(daily: pd.DataFrame) -> dict[str, int | str | None]:
    """
    Return daily completeness statistics.
    """
    days = len(daily)
    complete_days = int((daily["n_minutes"] == 1440).sum())
    partial_days = int(
        ((daily["n_minutes"] > 0) & (daily["n_minutes"] < 1440)).sum()
    )
    empty_days = int((daily["n_minutes"] == 0).sum())
    missing_minutes = int((1440 - daily["n_minutes"]).sum())

    if daily.empty:
        first_day = None
        last_day = None
    else:
        first_day = daily.index[0].strftime("%Y-%m-%d")
        last_day = daily.index[-1].strftime("%Y-%m-%d")

    return {
        "days": days,
        "complete_days": complete_days,
        "partial_days": partial_days,
        "empty_days": empty_days,
        "missing_minutes": missing_minutes,
        "first_day": first_day,
        "last_day": last_day,
    }


def main() -> None:
    if len(sys.argv) < 2:
        sys.exit("Usage: python project.py path/to/data.csv")

    elif len(sys.argv) > 2:
        sys.exit("Too many command-line arguments")

    input_path = sys.argv[1]

    try:
        file_hash = sha256_file(input_path)
        raw = load_raw(input_path)
    except FileNotFoundError:
        sys.exit("File does not exist")

    clean, cleaning_report = clean_minutes(raw)
    daily = to_daily(clean)
    daily_report = quality_report(daily)

    print(f"SHA-256: {file_hash}")
    print("\nData cleaning report:")
    print(cleaning_report)
    print("\nDaily quality report:")
    print(daily_report)


if __name__ == "__main__":
    main()
