"""Runnable offline quickstart for python-reading."""

from pathlib import Path

import pandas as pd


def load_articles(csv_path: str | Path) -> pd.DataFrame:
    """Load the semicolon-delimited Medium Python articles catalog."""
    return pd.read_csv(csv_path, sep=";")


def main() -> None:
    root = Path(__file__).resolve().parent.parent
    df = load_articles(root / "medium_python_articles.csv")
    print(f"Loaded {len(df)} articles across {df['Author'].nunique()} authors.")
    print(df.head(5).to_string(index=False))


if __name__ == "__main__":
    main()
