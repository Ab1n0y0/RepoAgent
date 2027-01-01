# RepoAgent: Query Budget Guard for Django

An opt-in Django middleware that reports requests running too many database queries, built with coding agents in a large open-source codebase.

## Features

- Per-request query budget across all database aliases
- **N+1 detection:** groups queries that differ only in values and reports the file and line
- `log` mode, or `raise` mode for development and tests
- Normalizes quoted strings and numbers out of reported SQL (see Limitations)

## Requirements

Python 3.12+, Git, and Docker for the demo.

## Install

```bash
git clone -b feature/query-budget https://github.com/YOUR_USERNAME/django.git
cd django
python3 -m venv ../venv && source ../venv/bin/activate
pip install -e .
```

## Configure

```python
MIDDLEWARE = [
    "django.middleware.query_budget.QueryBudgetMiddleware",
    # ...
]

QUERY_BUDGET = {"MAX_QUERIES": 50, "MAX_REPEATS": 5, "ACTION": "log"}
```

With `DEBUG = False`, add a logging handler or the warnings will not appear:

```python
LOGGING = {
    "version": 1,
    "disable_existing_loggers": False,
    "handlers": {"console": {"class": "logging.StreamHandler"}},
    "loggers": {"django.db.query_budget": {"handlers": ["console"]}},
}
```

Example output:

```text
GET '/slow/': possible N+1: 10x at /app/app.py:32: SELECT %s
```

## Test

```bash
cd tests && python runtests.py query_budget middleware
```

## Demo

Run from the `repoagent-demo` repository:

```bash
docker build --build-arg GH_USER=YOUR_USERNAME -t repoagent .
docker run -p 8000:8000 -e SECRET_KEY=change-me repoagent
curl http://localhost:8000/slow/
```

## Agent workflow

Spec, plan, implement in small slices, test, agentic code review, security audit, pull request. Guardrails: `AGENTS.md`, permission rules and a `PreToolUse` hook.

## Limitations

- Queries made while streaming a response are not counted.
- Async views are not tested.
- `raise` mode fires after the view runs, so writes are not rolled back.
- Dollar-quoted or double-quoted literals in raw SQL may appear in logs.
- No report is produced if the view raises.

## Results

| Metric | Value |
|---|---|
| Time to PR | _to fill_ |
| Tokens and cost | _to fill_ |
| Review findings fixed | _to fill_ |
