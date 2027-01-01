# Git-Based Employee Management System – Version Control and Team Collaboration

A local directory for registering, finding and maintaining fictional employee records. The project demonstrates persistent CRUD operations, feature branches and reproducible testing. It targets a single trusted operator.

## Run locally

Use Python 3.11+ with SQLite 3.37+ and Git. No third-party runtime packages are required. If using the ZIP, extract it and enter the project directory. Once published, the repository clone command is

```sh
git clone https://github.com/neel-bhadani/employee-management-system.git
cd employee-management-system
```

```sh
python3 app.py
```

Visit http://127.0.0.1:8000 and stop with Ctrl+C. Startup creates employees.sqlite3 and seeds 20 records only on first initialization. See [installation](docs/INSTALLATION.md).

## Demonstration

Check the four totals and three newest registrations. Add an employee using a unique email, a phone with 7–15 digits and an annual USD salary. Find the new code, inspect details, edit the designation and reload. Combine search with department and status, reverse the sort or page through results. Try cancelling deletion before confirming it. CSV downloads the full directory including salaries.

## Structure and design

- app.py serves REST and static assets using Python WSGI.
- backend/ holds SQLite transactions, validation and employee operations.
- database/schema.sql and database/seed_data.sql define one employees table with generated codes, unique emails and UTC timestamps. See [data design](docs/DATABASE_DESIGN.md).
- frontend/ uses HTML, responsive CSS and plain JavaScript.
- tests/ contains API, query and optional browser checks.
- docs/ contains reports, workflow and [screenshot capture instructions](docs/screenshots/README.md). Application screenshots are pending browser execution.

## REST API

|Method|Path|Result|
|---|---|---|
|GET|/api/employees|Newest first, full array. Filters and paging run in the browser.|
|POST|/api/employees|201 with saved employee|
|GET|/api/employees/1|Single employee by numeric ID|
|PUT|/api/employees/1|Replace editable fields and return saved row|
|DELETE|/api/employees/1|Deleted ID|
|GET|/api/employees.csv|UTF-8 download|

Send application/json for POST and PUT. Example body

```json
{"full_name":"Anita Rao","email":"anita@example.org","phone_number":"+12025550199","department":"Design","designation":"Designer","joining_date":"2025-04-12","salary":68000,"employment_status":"Active"}
```

Successful reads, updates and deletes return 200. JSON errors use an error property with 400 for validation, 404 for missing resources, 405 for unsupported methods, 409 for duplicate email and 500 for storage failures.

## Checks and collaboration

```sh
python3 -m unittest discover -s tests -v
node tests/query.cjs
```

Node 20+ is used only for JavaScript tests. See [test results](docs/TEST_REPORT.md). Branch from current main, stage related files, check diffs, test and commit. Local merges preserve feature boundaries. Remote publication and merged PR links remain pending. See [Git workflow](docs/GIT_WORKFLOW.md) and [audit](docs/SUBMISSION_CHECKLIST.md).

## Scope and credits

No login, audit trail or production server. Use fictional data only. Future work includes access controls, exact integer cents and server-side paging.

Project owner [neel-bhadani](https://github.com/neel-bhadani) · [Target repository](https://github.com/neel-bhadani/employee-management-system). OpenAI Codex generated the implementation, tests and documentation and executed the recorded local checks and commits. No independent review is claimed.

## Verification branch

The [verification workflow](.github/workflows/verification.yml) runs on pull requests into main or by manual dispatch once available on the default branch. It runs the API and JavaScript suites and attempts real xterm and Chromium captures. Inspect the execution-evidence artifact and job logs together. An artifact can contain partial results after a failed job. No hosted run has been verified.
