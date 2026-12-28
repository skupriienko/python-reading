# python-reading

![medium_python_articles.png](medium_python_articles.png)

**`python-reading`** is a curated, lightweight Python heritage repository preserved with modern 2026 packaging and verification guidance.

## The Problem: Noisy, Scattered Medium Python Digests

Finding high-signal Python and data-science reading across years of scattered email digests is noisy and time-consuming. `python-reading` packages a curated, searchable catalog of 2,769 Medium Python articles (`Title`, `Author`, `URL`) in a clean semicolon-delimited UTF-8 CSV.

## Quickstart

Run the offline catalog quickstart:

```bash
python examples/quickstart.py
```

Or query directly with `pandas`:

```python
import pandas as pd

df = pd.read_csv("medium_python_articles.csv", sep=";")
pandas_articles = df[df["Title"].str.contains("pandas", case=False, na=False)]
print(pandas_articles[["Title", "Author", "URL"]].head())
```

## Technical Architecture & Specialist Reference

- **Dataset (`medium_python_articles.csv`)**: UTF-8, semicolon-delimited (`;`) table with columns `Title`, `Author`, and `URL` (2,769 rows).
- **Validation (`tests/test_dataset.py`)**: Verifies schema integrity, non-empty row count, and HTTP(S) URL prefixes offline.

## Competitive Comparison Matrix

| Resource | Coverage | Notes |
| :--- | :--- | :--- |
| **`python-reading`** | **2,769 articles** (`sep=";"` CSV) | Offline static catalog with `Title`, `Author`, `URL` |
| **Modern 2026 stack** | `polars` / `uv` | Use `polars.read_csv(..., separator=";")` for fast filtering |

See [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md) and [docs/COMPETITIVE_RESEARCH.md](docs/COMPETITIVE_RESEARCH.md).

| Dimension | `python-reading` | `vinta/awesome-python` | Real Python | `roadmap.sh/python` |
| :--- | :---: | :---: | :---: | :---: |
| Offline structured CSV (2,769 rows) | Yes (`sep=";"`) | No (Markdown) | No (web) | No (web) |
| Active 2026 library recommendations | No (2020 archive) | Yes | Good | Topic level |
| Programmatic query (`pandas`/`polars`) | Native | Needs parser | No | No |
| Zero-egress offline filter | Yes | Via clone | No | Via clone |

## When NOT to Use

- Do not use this static 2020-era archive if you need live Medium publication feeds or up-to-date post engagement metrics.
- Do not parse `medium_python_articles.csv` with comma `,` as the delimiter; always pass `sep=";"`.

## Maintainer

Serhii Kupriienko (@skupriienko) — https://github.com/skupriienko · https://skupriienko.github.io/

## License

See [LICENSE.txt](LICENSE.txt).
