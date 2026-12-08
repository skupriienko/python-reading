# Specification: `python-reading`

## Purpose
Provide a curated, semicolon-delimited CSV catalog (`medium_python_articles.csv`) of Python and Data Science articles from Medium digests with title, author handle, and canonical URL.

## Dataset Schema (`medium_python_articles.csv`)
- Delimiter: `;` (UTF-8)
- Columns: `Title`, `Author`, `URL`

## Invariants
1. All rows conform to the 3-column semicolon-delimited schema.
2. Offline tests and examples validate the dataset without network access.
