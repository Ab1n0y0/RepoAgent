# Agent instructions (Django fork, feature/query-budget)
## Layout
- Code: django/middleware/query_budget.py
- Tests: tests/query_budget/
## Commands
- Test: cd tests && python runtests.py query_budget middleware
- Lint: black --check django tests && flake8 django/middleware tests/query_budget
## Rules
- Use public Django APIs; add no dependencies.
- Never log query parameters or literal values.
- Write a failing test before each fix.
- Do not edit unrelated files, and do not push.
- Stop and ask if a change touches django/db/.
