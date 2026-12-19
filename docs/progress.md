# RetailMind AI — Development Progress

## Project Overview

- Developer: Balakrishnan Premnath
- Institution: SLTC Research University
- Project Type: Individual Data Science Project
- Start Date: 19 December 2026
- Planned Duration: 14 Weeks
- Current Week: 01

---

## Week 01 — Project Foundation

### Day 01 — 19 December 2026

#### Objectives

- Configure the local development environment.
- Establish version control.
- Create a simulated purchasing dataset.
- Implement and test budget validation.

#### Completed Tasks

- [x] Verify Python, Git and VS Code installations
- [x] Create an isolated Python virtual environment
- [x] Initialize Git repository
- [x] Configure Git ignore rules
- [x] Create project README
- [x] Create five-product simulated dataset
- [x] Implement total purchasing cost calculation
- [x] Implement budget validation
- [x] Perform manual testing
- [x] Implement six automated tests
- [x] Record Python dependencies
- [x] Verify dependency consistency
- [ ] Review and commit project files
- [ ] Publish GitHub repository

#### Development Environment

| Tool | Version |
|---|---|
| Python | 3.12.10 |
| Git | 2.55.0.windows.4 |
| VS Code | 1.151.1 |
| PowerShell | 5.1 |
| pytest | 9.2.0 |

#### Files Created

- README.md
- .gitignore
- requirements.txt
- budget_checker.py
- examples/sample_order.csv
- tests/test_budget_checker.py
- docs/progress.md
- docs/decisions.md

#### Manual Testing Results

| Budget (LKR) | Cost (LKR) | Balance (LKR) | Status |
|---:|---:|---:|---|
| 100,000 | 96,000 | 4,000 | Within budget |
| 90,000 | 96,000 | -6,000 | Over budget |

#### Automated Testing Results

| Test Case | Result |
|---|---|
| Within budget | PASSED |
| Exact budget | PASSED |
| One rupee over budget | PASSED |
| Zero purchase | PASSED |
| Zero budget | PASSED |
| Sample order total | PASSED |

- Tests executed: 6
- Tests passed: 6
- Tests failed: 0
- Latest execution time: 0.03 seconds
- Dependency check: No broken requirements found

#### Issues Resolved

- Corrected an accidentally nested tests directory.
- Verified that all six tests passed after restructuring.

#### Concepts Covered

- Python virtual environments
- Git version control
- CSV processing
- Python functions and dictionaries
- Data type conversion
- Budget constraints
- Boundary value testing
- Automated testing
- Dependency management

#### Understanding Check

- [ ] Explain budget validation independently
- [ ] Explain boundary value testing
- [ ] Rebuild the budget checking function without assistance

#### Current Limitations

- Uses simulated retail data.
- Validates a predefined purchase order.
- Does not yet optimize purchasing quantities.
- Does not yet validate malformed CSV records.
- Does not yet support sales forecasting.

#### Git Commit History

- 0193402 — Define retail purchasing problem and project objectives
- Additional development commits are recorded in Git history.

#### Next Actions

- Review and commit project files.
- Configure the GitHub repository.
- Verify the project from a clean environment.
- Continue with product data modelling and validation.