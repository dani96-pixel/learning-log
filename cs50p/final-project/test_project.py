import numpy as np
import pandas as pd

from project import clean_minutes, to_daily


def raw(rows):
    """Build raw data from rows of (utc time, open, high, low, close, volume)."""
    frame = pd.DataFrame(
        rows, columns=["Timestamp", "Open", "High", "Low", "Close", "Volume"]
    )
    epoch = pd.Timestamp("1970-01-01", tz="UTC")
    times = pd.to_datetime(frame["Timestamp"], utc=True)
    frame["Timestamp"] = (times - epoch) // pd.Timedelta("1s")  # Unix seconds
    return frame


def test_clean_sorts_and_uses_utc():
    clean, _ = clean_minutes(raw([
        ("2020-01-01 00:01", 11, 11, 11, 11, 1),
        ("2020-01-01 00:00", 10, 10, 10, 10, 1),
    ]))
    assert list(clean["Open"]) == [10, 11]
    assert clean.index[0] == pd.Timestamp("2020-01-01 00:00", tz="UTC")


def test_clean_handles_duplicates():
    clean, report = clean_minutes(raw([
        ("2020-01-01 00:00", 10, 10, 10, 10, 1),
        ("2020-01-01 00:00", 10, 10, 10, 10, 1),  # exact copy
        ("2020-01-01 00:01", 11, 11, 11, 11, 1),
        ("2020-01-01 00:01", 12, 12, 12, 12, 1),  # conflict: keep the last
    ]))
    assert list(clean["Close"]) == [10, 12]
    assert report["exact_duplicates"] == 1
    assert report["conflicting_duplicates"] == 1


def test_clean_drops_invalid_rows():
    clean, report = clean_minutes(raw([
        ("2020-01-01 00:00", 10, 10, 10, 10, 1),
        ("2020-01-01 00:01", 0, 10, 0, 10, 1),    # zero price
        ("2020-01-01 00:02", 10, 9, 11, 10, 1),   # high below low
        ("2020-01-01 00:03", 10, 11, 9, 12, 1),   # close above high
        ("2020-01-01 00:04", np.nan, np.nan, np.nan, np.nan, np.nan),
        ("2020-01-01 00:05", 10, 10, 10, 10, -1),  # negative volume
    ]))
    assert len(clean) == 1
    assert report["invalid_rows"] == 5


def test_daily_aggregation_by_hand():
    clean, _ = clean_minutes(raw([
        ("2020-01-01 00:00", 10, 12, 9, 11, 1),
        ("2020-01-01 12:00", 11, 15, 11, 14, 2),
        ("2020-01-01 23:59", 14, 14, 8, 13, 3),
        ("2020-01-02 00:00", 20, 21, 19, 20, 4),
    ]))
    daily = to_daily(clean)
    first = daily.iloc[0]
    assert daily.index[0] == pd.Timestamp("2020-01-01", tz="UTC")
    assert (first["Open"], first["High"], first["Low"], first["Close"]) == (10, 15, 8, 13)
    assert first["Volume"] == 6
    assert first["n_minutes"] == 3
    assert daily.iloc[1]["Open"] == 20


def test_empty_day_is_not_invented():
    clean, _ = clean_minutes(raw([
        ("2020-01-01 10:00", 10, 10, 10, 10, 1),
        ("2020-01-03 10:00", 12, 12, 12, 12, 1),
    ]))
    daily = to_daily(clean)
    gap = daily.iloc[1]
    assert len(daily) == 3
    assert gap["Close"] == 10                          # carried forward
    assert gap[["Open", "High", "Low"]].isna().all()   # nothing to trade at
    assert gap["Volume"] == 0
    assert gap["n_minutes"] == 0
