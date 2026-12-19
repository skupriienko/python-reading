"""Offline unit tests for python-reading dataset."""

from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parent.parent


def test_medium_articles_csv_schema_and_rows() -> None:
    df = pd.read_csv(ROOT / "medium_python_articles.csv", sep=";")
    assert list(df.columns) == ["Title", "Author", "URL"]
    assert len(df) > 2000
    assert df["URL"].dropna().str.startswith("http").all()
