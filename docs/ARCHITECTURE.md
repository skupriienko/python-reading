# Architecture: `python-reading` (Heritage Catalog)

`python-reading` is a preserved, offline-searchable heritage catalog of **2,769 Medium Python articles** (`Title`, `Author`, `URL`) packaged in a clean semicolon-delimited UTF-8 CSV (`medium_python_articles.csv`). It includes a runnable quickstart (`examples/quickstart.py`) and offline schema validation (`tests/test_dataset.py`).

## System Layout (ASCII Architecture)

```text
+-----------------------------------------------------------------------+
|  Dataset Artifact: `medium_python_articles.csv` (2,769 rows, UTF-8)   |
|  - Delimiter : semicolon (`;`)                                        |
|  - Columns   : `Title`, `Author`, `URL`                               |
+-----------------------------------------------------------------------+
                                   |
                                   v
+-----------------------------------------------------------------------+
|  Verification Layer: `tests/test_dataset.py`                          |
|  - Asserts schema columns (`Title`, `Author`, `URL`)                  |
|  - Asserts non-empty row count (2,769 preserved entries)              |
|  - Asserts valid `http://` / `https://` URL prefixes offline          |
+-----------------------------------------------------------------------+
                                   |
                                   v
+-----------------------------------------------------------------------+
|  Consumer Layer: `examples/quickstart.py` | `pandas` | `polars`       |
|  - `pd.read_csv("medium_python_articles.csv", sep=";")`               |
|  - `pl.read_csv("medium_python_articles.csv", separator=";")`         |
+-----------------------------------------------------------------------+
```

## Repository Structure & Key Artifacts

| Path | Role | Contract / Invariant |
| :--- | :--- | :--- |
| `medium_python_articles.csv` | Primary dataset | UTF-8, `;`-delimited, 2,769 rows (`Title`, `Author`, `URL`) |
| `medium_python_articles.png` | Visual overview banner | Displayed in `README.md` |
| `examples/quickstart.py` | Runnable offline demo | Demonstrates filtering catalog entries locally |
| `tests/test_dataset.py` | Offline integrity test | Checks schema, row count, and URL prefixes |
| `LICENSE.txt` | Licensing terms | Preserved repository license |

## Core Data Invariants

1. **Row Preservation (`2,769` entries):** All original curated rows remain intact without silent pruning or rewriting.
2. **Semicolon Delimiter (`;`):** Article titles frequently contain commas, so the dataset uses `;` rather than `,` to prevent column splitting.
3. **UTF-8 Encoding:** Clean UTF-8 text supporting international author names and typography.
4. **Offline Verifiability:** `tests/test_dataset.py` validates structure without issuing live HTTP requests to Medium.
5. **Read-Only Archive Semantics:** Static 2020-era snapshot—consumers should not assume live engagement metrics.
6. **Zero Runtime Daemon:** Direct file consumption via Python `csv`, `pandas`, or `polars`.

## End-to-End Usage Flow

1. **Load Catalog:** Read `medium_python_articles.csv` using `sep=";"` (`pandas`) or `separator=";"` (`polars`) or stdlib `csv.DictReader(..., delimiter=";")`.
2. **Filter by Topic/Author:** Perform case-insensitive substring or regex matching on `Title` or `Author`.
3. **Validate Offline:** Run `pytest tests/test_dataset.py` to confirm schema integrity after any fork or copy.
4. **Resolve Links Safely:** Check archived snapshots (e.g., Wayback Machine) if an external Medium article has moved or entered a paywall.

## Quality & Verification Gates

- **Dataset Test:** `tests/test_dataset.py` verifies required columns, row count, and HTTP(S) URL prefixes offline.
- **Quickstart Check:** `python examples/quickstart.py` exercises catalog inspection locally.
- **Link-Rot Awareness:** Because static URLs from 2020 decay over time, external link liveness should be checked separately via tools like `lychee`.

## Performance & Resource Profile

| Operation | Tool | Complexity | Network Egress |
| :--- | :--- | :---: | :---: |
| Load CSV | stdlib `csv` / `pandas` / `polars` | `O(n)` (2,769 rows) | None (0 bytes) |
| Substring filter | Vectorized `str.contains` | Sub-millisecond | None (0 bytes) |
| Schema validation | `tests/test_dataset.py` | Instant | None (0 bytes) |

## AIAG-VDA FMEA (Failure Modes & Effects Analysis)

| # | Failure Mode | Effect | S | O | D | RPN | Mitigation |
| :---: | :--- | :--- | :---: | :---: | :---: | :---: | :--- |
| 1 | Parsed with default `,` delimiter | Misaligned columns / errors | 7 | 4 | 2 | 56 | Explicit `sep=";"` in README & quickstart |
| 2 | Link rot on 2020-era Medium URLs | 404 or paywall hit | 5 | 4 | 3 | 60 | Documented static archive; pair with Wayback / `lychee` |
| 3 | Accidental row truncation on edit | Lost heritage entries | 8 | 2 | 2 | 32 | `tests/test_dataset.py` row-count check |
| 4 | Non-UTF-8 reader encoding | Garbled author names | 4 | 3 | 2 | 24 | Documented UTF-8 encoding |
| 5 | Treated as live news feed | Stale recommendations | 5 | 3 | 2 | 30 | Explicit `When NOT to Use` notice |
| 6 | Duplicate URL entries | Redundant hits | 3 | 3 | 3 | 27 | Deduplicate downstream if needed |

## Security & Operational Boundaries

- **Static Local Data:** Contains only public `Title`, `Author`, and `URL` metadata—no credentials, PII, or executable scripts.
- **Zero Egress:** Reading, filtering, and testing the CSV require zero network connections.
- **Non-Goals:** `python-reading` is not a live Medium RSS scraper, not a full-text article mirror, and not a modern Python package dependency index (use `vinta/awesome-python` or `roadmap.sh/python`).

## Modern 2026 Consumption Pattern
- Use `uv` to manage your local analysis environment cleanly.
- Use `polars.read_csv("medium_python_articles.csv", separator=";")` for fast columnar filtering.
- Use `ruff` and `pytest` when extending `tests/test_dataset.py` or downstream notebooks.

## Data Schema Reference
| Column | Type | Description |
| :--- | :--- | :--- |
| `Title` | `string` (UTF-8) | Curated Medium Python article title |
| `Author` | `string` (UTF-8) | Published author name |
| `URL` | `string` (HTTP/S) | Original Medium article link |

## Archival Integrity Notes
- All **2,769** entries are preserved verbatim as a historical snapshot.
- Do not overwrite `medium_python_articles.csv` with automated link-deletion scripts without archiving removed rows.
- Preserve `LICENSE.txt` and attribution when redistributing derivatives.

## Quick Verification Commands
```bash
python examples/quickstart.py
pytest tests/test_dataset.py
```

## Summary of Design Goals
- Simple, human-readable semicolon-delimited UTF-8 CSV format.
- Instant offline querying with zero database setup.
- Deterministic schema verification in `tests/test_dataset.py`.
- Honest framing as a curated 2020-era heritage archive.
