# Activate venv (if you used .venv)
.\.venv\Scripts\Activate.ps1

# Lint
python -m ruff check .

# Run tests and generate coverage + junit XML (runner already writes junit-results.xml)
python -m coverage run --source=. run_insurance_tests.py
python -m coverage xml -o reports/coverage.xmlContributing
============

Thanks for your interest in this test suite. This file explains how to run tests locally and how to contribute.

Running the tests
- Create a virtual environment and activate it (PowerShell):

```powershell
python -m venv .venv; .\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python run_insurance_tests.py
```

Pre-commit hooks
- Install pre-commit and set up the git hooks:

```powershell
pip install pre-commit
pre-commit install
pre-commit run --all-files
```

Code style
- We use `ruff` for linting/formatting. Please run it locally before committing.

Tests
- Keep unit tests small and deterministic. Use `test_data/` for static inputs where possible.

License
- See `LICENSE` in the repo root.
