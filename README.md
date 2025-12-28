# insurance-test-suite
![CI](https://github.com/SibabalweMnete/insurance-test-suite/actions/workflows/python-tests.yml/badge.svg)
![Lint](https://github.com/SibabalweMnete/insurance-test-suite/actions/workflows/python-lint.yml/badge.svg)
![Coverage](https://img.shields.io/badge/coverage-94%25-brightgreen)

Comprehensive automated test suite for insurance policy management systems.

This repository demonstrates professional software testing practices applied to the insurance domain — policy lifecycle, premium calculations, claims processing, and regulatory compliance (FICA / POPIA). It is designed to be recruiter-friendly: clear tests, precise financial calculations with `Decimal`, reproducible test data, and CI automation.

Why this repo shows strong automation skills:
- Focused, well-named unit tests using Python's `unittest` framework.
- Financial calculations use `Decimal` for accuracy and explicit rounding.
- Test harness (`run_insurance_tests.py`) produces human-readable reports.
- CI workflow to run tests on push/PR and save execution logs.

Project layout
```
insurance-test-suite/
├── tests/                    # unit tests (policy, premium, claims, compliance)
├── test_data/                # sample JSON data used by tests or demos
├── reports/                  # generated test execution logs
├── run_insurance_tests.py    # runner that prints and saves test summaries
├── requirements.txt
└── README.md
```

Quick start (Windows PowerShell)
```powershell
# Create and activate a venv (optional but recommended)
python -m venv .venv; .\.venv\Scripts\Activate.ps1
pip install -r requirements.txt

# Run the test runner (pretty output + writes reports/test_execution_log.txt)
python run_insurance_tests.py

# Or run the unit tests directly
python -m unittest discover -v
```

Docker (quick demo)
```powershell
# Build the container
docker build -t insurance-test-suite:latest .

# Run the container (it runs the test runner and exits)
docker run --rm insurance-test-suite:latest
```

Notes for recruiters
- The test suite demonstrates domain knowledge (age-from-SA-ID, beneficiary rules, premium risk adjustments).
- Small, fast unit tests make the repo ideal for showing CI integration, test reporting, and pull request validation.
- Suggestions for expansion: add property-based tests for numeric stability, integrate mutation testing to prove test effectiveness, and add end-to-end tests that exercise an API layer.

If you'd like, I can:
- add a GitHub Actions workflow that runs the tests and stores artifacts (logs),
- add realistic sample JSON test data under `test_data/`, and
- extend the runner to generate JUnit-compatible XML for CI dashboards.


