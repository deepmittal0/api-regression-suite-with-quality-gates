# API Regression Suite with Quality Gates

**Portfolio project #22**  
**Target roles:** QA Tester  
**Suggested stack:** PyTest, GitHub Actions, Allure

## Status
The runnable example below demonstrates one part of the proposed stack using Python and SQLite.

## Data and security
Use synthetic or authorized data only. Keep API keys in environment variables and do not commit credentials or personal/confidential data.

## Worked example

Compare expected and observed HTTP responses. Run the example from the repository root using Python 3. It uses the standard library and opens an in-memory database.

```sh
python example/run.py
```

### Expected output

```text
route | expected | observed | passed
/missing | 404 | 500 | 0
/health | 200 | 200 | 1
```

Change the synthetic observations in [fixture.sql](example/fixture.sql), then rerun to see how the result changes. The calculation and ordering are in [report.sql](example/report.sql).

[Watch the illustrated example (MP4)](example/walkthrough.mp4)
