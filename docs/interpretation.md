# Reading the results

The recorded /missing response is an intentional failing example. The local HTTP contract tests exercise the expected 404 independently.

## Metric definitions

- **Routes checked** uses `count(*)`.
- **Passing contracts** uses `sum(passed)`.
- **Regressions** uses `sum(1-passed)`.
