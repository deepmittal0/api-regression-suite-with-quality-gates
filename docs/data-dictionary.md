# Input dictionary

All rows are synthetic. Each CSV row represents one observation. Empty CSV fields are SQL NULL.

| Field | SQLite definition | Example |
|---|---|---|
| `route` | TEXT NOT NULL | /health |
| `expected` | INTEGER NOT NULL | 200 |
| `observed` | INTEGER NOT NULL | 200 |
