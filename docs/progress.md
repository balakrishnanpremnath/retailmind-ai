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

---

### Day 03 — 25–26 December 2026

#### Development Focus

Product validation, financial analytics, profitability
reporting and real-world store selection.

#### Completed Tasks

- [x] Create product analytics feature branch
- [x] Establish reusable Python package structure
- [x] Implement product field validation
- [x] Implement duplicate SKU detection
- [x] Validate complete product datasets
- [x] Calculate gross profit per unit
- [x] Calculate gross margin and markup
- [x] Calculate revenue and cost of goods sold
- [x] Calculate total gross profit
- [x] Generate simulated product profitability report
- [x] Implement product ranking and loss detection
- [x] Select a real-world single-store dataset
- [x] Extract 2,700 historical records
- [x] Validate extracted dataset integrity
- [x] Execute 75 automated tests
- [ ] Complete Pull Request #2

#### Automated Testing Results

| Test Category | Passed |
|---|---:|
| Budget validation | 6 |
| Product validation | 15 |
| Financial analytics | 25 |
| Profitability reporting | 10 |
| Product ranking | 7 |
| Store dataset validation | 12 |
| Total | 75 |

Latest recorded execution time: 1.09 seconds.
Failures: 0
Skipped tests: 0

#### Simulated Product Profitability Findings

| Product | Profit per Unit (LKR) | Margin | Markup |
|---|---:|---:|---:|
| Rice | 50 | 14.29% | 16.67% |
| Sugar | 50 | 16.67% | 20.00% |
| Tea | 80 | 16.67% | 20.00% |
| Milk Powder | 150 | 12.00% | 13.64% |
| Biscuits | 50 | 25.00% | 33.33% |

#### Real-World Dataset Selection

Source: FreshRetailNet-50K training split.

- Selected store ID: 108
- Active products: 30
- Historical records: 2,700
- Historical period: 90 days
- Selection-period stockout rate: 26.53%

#### Issues Resolved

- Resolved a circular import in financial analytics.
- Restored missing financial test cases.
- Verified test collection counts after code changes.
- Separated simulated financial calculations from
  normalized real-world sales analysis.

#### Git Commit History

| Commit | Description |
|---|---|
| 6dd38af | Product field validation |
| 0408ad2 | Duplicate SKU and dataset validation |
| b6fed1c | Gross profit, margin and markup |
| 4b05302 | Revenue and total gross profit |
| de19cc0 | Profitability report generation |
| 45d6c99 | Product ranking and loss detection |
| 8f22076 | Single-store selection and integrity tests |

#### Remaining Work

- Add synthetic fixtures for dataset-independent testing.
- Test store selection against changes in future observations.
- Develop the retail database schema.
- Implement historical sales and inventory processing.
- Review and merge the feature branch.

---

### Day 04 — 26 December 2026

#### Development Focus

Database engineering, transactional data ingestion,
SQL business analytics and financial reconciliation.

#### Completed Tasks

- [x] Create database development branch
- [x] Design initial relational database architecture
- [x] Implement SQLite products table
- [x] Configure database integrity constraints
- [x] Enable foreign key enforcement
- [x] Implement reusable database connections
- [x] Create permanent SQLite database
- [x] Implement product extraction and transformation
- [x] Implement transactional data loading
- [x] Verify transaction rollback
- [x] Implement idempotent UPSERT operations
- [x] Develop SQL product analytics
- [x] Develop category-level analytics
- [x] Implement SQL and Python reconciliation tests
- [x] Execute 111 automated tests
- [ ] Complete Pull Request #3

#### Development Environment

| Technology | Version |
|---|---|
| Python | 3.12.10 |
| SQLite | 3.49.1 |
| pytest | 9.2.0 |

#### Automated Testing Results

| Test Category | Passed |
|---|---:|
| Budget validation | 6 |
| Product validation | 15 |
| Financial analytics | 25 |
| Profitability reporting | 10 |
| Product ranking | 7 |
| Store dataset validation | 12 |
| Database validation | 12 |
| Product ETL | 14 |
| SQL analytics | 10 |
| Total | 111 |

Latest recorded execution time: 1.96 seconds.
Failed tests: 0.
Skipped tests: 0.

#### Database Implementation

- Database engine: SQLite
- Persistent database: data/retailmind.db
- Implemented table: products
- Primary key: sku
- Imported simulated products: 5
- Foreign key enforcement: Enabled

#### ETL Validation

| Operation | Observed Result |
|---|---|
| Initial import | 5 products inserted |
| First repeated import after UPSERT | 0 changes |
| Second repeated import | 0 changes |
| Invalid record insertion | Rejected in tests |
| Transaction rollback | Successful |
| Existing price update | Successful in tests |

#### SQL Business Findings

The following results are based on simulated product data.

| Metric | Result |
|---|---|
| Total products | 5 |
| Total categories | 5 |
| Average product margin | 16.93% |
| Highest margin category | Snacks |
| Highest product margin | 25.00% |
| Highest gross profit per unit | LKR 150 |
| Loss-making products | 0 |

The average product margin is an unweighted average.
Store-level gross margin requires actual sales revenue
and cost of goods sold.

#### Technical Skills Practised

- Relational database design
- SQL constraints
- Transaction management
- ETL pipeline development
- Idempotent data ingestion
- SQLite UPSERT
- SQL aggregation
- Data reconciliation
- Database integration testing
- Exception handling

#### Git Commit History

| Commit | Description |
|---|---|
| fc2dd32 | SQLite schema and database constraints |
| 90d73b3 | Transactional product ETL pipeline |
| 27eb4fd | Idempotent product ingestion |
| 4fe782b | SQL analytics and reconciliation tests |

#### Current Limitations

- Only the products table has been implemented.
- Product financial calculations use simulated LKR data.
- Historical transaction prices are not yet stored.
- Real-world normalized sales remain separate.
- Additional database relationships are pending.

#### Next Actions

- Complete Pull Request #3.
- Design historical sales transaction tables.
- Generate reproducible synthetic sales records.
- Implement sales ingestion and validation.
- Introduce inventory snapshots and purchase orders.