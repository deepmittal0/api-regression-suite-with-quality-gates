# API Regression Suite with Quality Gates

![Python 3.12](https://img.shields.io/badge/Python-3.12-177e89?style=flat) ![SQL SQLite](https://img.shields.io/badge/SQL-SQLite-177e89?style=flat) ![Docker demo](https://img.shields.io/badge/Docker-demo-177e89?style=flat) [![Portfolio checks](https://github.com/deepmittal0/api-regression-suite-with-quality-gates/actions/workflows/portfolio.yml/badge.svg)](https://github.com/deepmittal0/api-regression-suite-with-quality-gates/actions/workflows/portfolio.yml)

Checks expected and observed HTTP status codes and flags routes that fail their response contract.

## Business impact

Measured on the bundled synthetic fixture. These figures describe the example workload.

| Metric | Sample result |
|---|---:|
| Routes checked | 3 |
| Passing contracts | 2 |
| Regressions | 1 |

The recorded /missing response is an intentional failing example. The local HTTP contract tests exercise the expected 404 independently.

## Architecture

```mermaid
flowchart TD
    A["Route observations · CSV"] --> B["Typed SQLite table"]
    B --> C["Api Testing rules"]
    C --> D["Decision rows"]
    C --> E["Three aggregate KPIs"]
    D --> F["Report view"]
    E --> F
```

## Features

- Inspect [input definitions](docs/data-dictionary.md) and change the [synthetic data](data/observations.csv).
- Trace a decision through the [query](sql/report.sql) and [metric formulas](docs/interpretation.md).
- Export report rows as CSV for downstream analysis.
- [docs/openapi.json](docs/openapi.json)
- [docs/run-service.md](docs/run-service.md)
- [postman/contracts.json](postman/contracts.json)

## Tech stack

Python 3.12 · SQLite 3.37+ (STRICT tables) · HTTP API · Docker. The main report uses the Python standard library.
Install `python -m pip install -r requirements.txt` before running the legacy or optional tools.

## Screenshots and demo

![Measured sample results for API Regression Suite with Quality Gates](assets/report-view.png)

[Open the HTML dashboard source](docs/dashboard.html) · [Original illustrated walkthrough](https://github.com/deepmittal0/api-regression-suite-with-quality-gates/blob/project-improvements/example/walkthrough.mp4)


## Quick start

From the repository root, with Python 3.12 installed:

```sh
python report.py
python report.py --input data/observations.csv --csv
```

Open `docs/dashboard.html` in a browser for the bundled sample view. The live CLI recalculates every time it runs.

## Sample output

First decision row. [Full output](docs/sample-output.json).

```json
{
  "route": "/missing",
  "expected": 404,
  "observed": 500,
  "passed": 0
}
```

## Folder tree

```text
.github/
.gitignore
.pre-commit-config.yaml
Dockerfile
assets/
data/
docs/
example/
portfolio-metadata.json
postman/
report.py
requirements-dev.txt
requirements.txt
server.py
sql/
tests/
```

## Tests

```sh
python -m pip install -r requirements-dev.txt -r requirements.txt
python -m pytest --cov=report --cov-fail-under=60
```

The coverage gate applies to the reporting module. The reference fixture, CSV export, JSON output, malformed header and empty input are tested.
- `python server.py --help`

## Roadmap

Validate the decision rule on a larger authorised sample, record failure cases, and measure the effect on the decision described above.

## Author and contact

Deep Mittal · Bengaluru · [GitHub](https://github.com/deepmittal0) · [LinkedIn](https://www.linkedin.com/in/deepmittal0/) · [Email](mailto:itsdeepmittal@gmail.com)
