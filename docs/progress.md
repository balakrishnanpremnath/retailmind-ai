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

---

### Day 02 — 19 December 2026

#### Objectives

- Establish a feature branch workflow.
- Integrate real-world retail data.
- Perform exploratory data analysis.
- Validate dataset integrity and investigate anomalies.

#### Completed Tasks

- [x] Create feature branch feat/product-validation
- [x] Create simulated product master dataset
- [x] Integrate FreshRetailNet-50K training data
- [x] Install Pandas, NumPy and PyArrow
- [x] Implement memory-efficient batch processing
- [x] Validate missing values and duplicate records
- [x] Verify daily time-series continuity
- [x] Investigate discount anomalies
- [x] Validate hourly sales consistency
- [x] Validate hourly stockout consistency
- [x] Prepare data quality report
- [x] Run existing regression tests
- [ ] Add automated tests for data quality rules
- [ ] Complete GitHub pull request

#### Dataset Summary

| Metric | Result |
|---|---:|
| Training records | 4,500,000 |
| Columns | 19 |
| Cities | 18 |
| Stores | 898 |
| Products | 865 |
| Store-product combinations | 50,000 |
| Calendar days | 90 |
| Duplicate keys | 0 |
| Missing daily records | 0 |
| Discount anomalies | 34 |
| Hourly sales consistency | 100% |
| Stockout consistency | 100% |

#### Business Findings

- Stockout hour rate was 19.8771%.
- Stockouts affected 44.2668% of store-product days.
- Average stockout hours per affected day were 7.18.
- All 34 unusual discount multipliers involved product 37.

#### Technical Skills Practised

- Pandas data manipulation
- NumPy vectorization
- PyArrow batch processing
- SQLite composite keys
- SQL aggregation and common table expressions
- Data quality validation
- Anomaly detection
- Feature engineering
- Git feature branches

#### Testing

- Existing automated tests passed: 6/6
- Latest pytest execution time: 0.03 seconds
- Data quality scripts executed manually on the training split.

#### Limitations

- Sales quantities are normalized.
- Actual lost demand remains unobserved.
- Procurement costs and supplier lead times remain simulated.
- The cause of the unusual discount multipliers is unconfirmed.

#### Next Actions

- Add automated tests for data validation.
- Complete the feature branch review.
- Prepare a single-store analysis subset.
- Continue product validation and profitability analysis.