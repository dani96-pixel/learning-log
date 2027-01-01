import hashlib

import pandas as pd

from project import load_raw, quality_report, sha256_file


def test_sha256_file_matches_known_hash(tmp_path):
    path = tmp_path / "data.bin"
    path.write_bytes(b"abc")
    assert sha256_file(path) == hashlib.sha256(b"abc").hexdigest()


def test_load_raw_reads_csv(tmp_path):
    path = tmp_path / "data.csv"
    path.write_text("Timestamp,Open,High,Low,Close,Volume\n60,1,2,1,2,5\n")
    raw = load_raw(path)
    assert len(raw) == 1
    assert raw.loc[0, "High"] == 2


def test_quality_report_counts_days():
    daily = pd.DataFrame(
        {"n_minutes": [1440, 1000, 0, 1440]},
        index=pd.date_range("2020-01-01", periods=4, tz="UTC"),
    )
    assert quality_report(daily) == {
        "days": 4,
        "complete_days": 2,
        "partial_days": 1,
        "empty_days": 1,
        "missing_minutes": 1880,
        "first_day": "2020-01-01",
        "last_day": "2020-01-04",
    }
