# RetailMind AI — Technical Decision Log

This document records important technical decisions, their
justifications and associated trade-offs throughout development.

---

## DEC-001 — Programming Language

Date: 19 December 2026
Status: Accepted

### Decision

Use Python as the primary programming language.

### Rationale

Python provides a strong ecosystem for data processing,
machine learning, mathematical optimization and visualization.

### Trade-off

Computationally intensive operations may require optimized
libraries and careful resource management.

---

## DEC-002 — Environment Management

Date: 19 December 2026
Status: Accepted

### Decision

Use Python venv and pip for dependency management.

### Rationale

An isolated environment reduces dependency conflicts between
projects and supports reproducible development.

### Trade-off

Dependencies must be maintained and tested when upgrading.

---

## DEC-003 — Initial Dataset

Date: 19 December 2026
Status: Accepted

### Decision

Begin development with a five-product simulated retail dataset.

### Rationale

A small controlled dataset allows manual verification,
repeatable testing and development without private business data.

### Trade-off

Simulated data cannot establish real-world business performance.

---

## DEC-004 — Initial Data Processing

Date: 19 December 2026
Status: Accepted

### Decision

Use the Python standard library CSV module for the initial
purchasing calculation.

### Rationale

The initial dataset is small and does not require additional
data processing dependencies.

### Trade-off

More complex transformations will be easier to implement
using Pandas in later development stages.

---

## DEC-005 — Budget Validation

Date: 19 December 2026
Status: Accepted

### Decision

Use a less-than-or-equal comparison to validate purchase costs
against the available budget.

### Business Rule

Total purchasing cost must be less than or equal to the budget.

### Formula

Total Cost = Sum of (Unit Cost × Pack Size × Order Packs)

Remaining Budget = Available Budget - Total Cost

### Rationale

An order that exactly matches the available budget is valid.

### Trade-off

Budget validation alone cannot determine the optimal
combination of products.

---

## DEC-006 — Automated Testing

Date: 19 December 2026
Status: Accepted

### Decision

Use pytest for automated testing.

### Rationale

Pytest supports readable assertions, automatic test discovery
and repeatable verification of business rules.

### Trade-off

Test cases require ongoing maintenance as business rules evolve.

---

## DEC-007 — Currency Representation

Date: 19 December 2026
Status: Accepted

### Decision

Use integer LKR values for the initial prototype.

### Rationale

Whole-rupee calculations avoid floating-point rounding errors
for the current simulated dataset.

### Trade-off

Fractional currency values are currently unsupported.
Future optimization will use consistent integer minor units.

---

## DEC-008 — Version Control and Privacy

Date: 19 December 2026
Status: Accepted

### Decision

Use Git for version control and exclude virtual environments,
private datasets, credentials and generated cache files.

### Rationale

This supports maintainable source code and reduces the risk
of publishing sensitive information.

### Trade-off

Excluded dependencies and local resources must be recreated
when setting up a new development environment.

---

## DEC-009 — Discount Anomaly Handling

Date: 19 December 2026
Status: Accepted

### Observation

Analysis of 4,500,000 training records identified
34 discount multipliers exceeding the expected range.

All flagged records belonged to product ID 37
across six stores.

### Decision

Preserve original discount values and create a
binary discount_anomaly indicator.

### Rationale

The unusual values may represent legitimate pricing
variations or data processing issues.

Removing observations without supporting evidence
could introduce bias and disrupt daily time-series
continuity.

### Trade-off

Future forecasting models must be evaluated for
sensitivity to unusual discount values.

### Validation Results

- Flagged records: 34
- Affected stores: 6
- Affected products: 1
- Minimum flagged multiplier: 1.019
- Maximum flagged multiplier: 1.088

### Outcome

The anomaly detection script successfully exported
all 34 flagged records for further investigation.
Original training data remains unchanged.

---

## DEC-010 — Modular Application Architecture

Date: 26 December 2026
Status: Accepted

### Decision

Organize reusable business logic within the retailmind Python
package using separate modules for validation, financial
analytics, reporting and product ranking.

### Rationale

Modular development improves maintainability, code reuse,
independent testing and future dashboard integration.

### Trade-off

Multiple modules require consistent import management
and clear responsibilities.

---

## DEC-011 — Financial Calculation Precision

Date: 26 December 2026
Status: Accepted

### Decision

Use integer LKR values for monetary inputs and Python Decimal
for gross margin and markup percentages.

Apply ROUND_HALF_UP to two decimal places for percentage results.

### Rationale

Decimal arithmetic provides predictable rounding behaviour
for financial calculations.

### Trade-off

Rounded percentages may produce ties between products
with slightly different underlying profitability.

---

## DEC-012 — Product Validation Strategy

Date: 26 December 2026
Status: Accepted

### Decision

Validate required text fields, positive integer prices,
positive pack sizes and non-negative supplier lead times.

Normalize SKU comparisons using uppercase conversion
and whitespace removal.

### Rationale

Consistent identifiers reduce duplicate product records.
Same-day delivery remains valid.

Products sold below their purchasing cost are retained
to support loss analysis.

### Trade-off

The current prototype supports whole-unit quantities
and whole-rupee prices only.

---

## DEC-013 — Single-Store Dataset Selection

Date: 26 December 2026
Status: Accepted

### Decision

Select Store 108 from the FreshRetailNet-50K training dataset
using a predefined historical selection cutoff.

### Selection Criteria

- Selection period: 28 March to 22 May 2024
- Complete 56-day product history
- At least one positive sales day per selected product
- Eligible store size of 20 to 50 active products
- Target size of 30 products
- Lowest store ID used to resolve ties

### Results

- Candidate stores evaluated: 898
- Eligible stores: 365
- Selected store: 108
- Selected products: 30
- Extracted records: 2,700
- Historical coverage: 90 days

### Rationale

A manageable single-store dataset supports efficient
development on limited computing resources.

### Trade-off

Results from one store may not generalize to other stores.
Normalized sales cannot directly represent physical
purchasing quantities.

---

## DEC-014 — Chronological Data Partitioning

Date: 26 December 2026
Status: Accepted

### Decision

Separate historical observations chronologically.

| Partition | Days | Records |
|---|---:|---:|
| Initial training and selection | 56 | 1,680 |
| Validation | 34 | 1,020 |

The separate evaluation dataset remains reserved
for final assessment.

### Rationale

Chronological partitioning helps prevent future information
from influencing earlier forecasting decisions.

### Trade-off

Limited historical coverage restricts the analysis
of long-term seasonal patterns.

---

## DEC-015 — Local Dataset Testing

Date: 26 December 2026
Status: Accepted

### Decision

Use pytest fixtures to validate the extracted store dataset.
Skip local dataset tests when the required Parquet file
is unavailable.

### Rationale

The repository excludes downloaded datasets while retaining
reusable validation tests.

### Trade-off

A clean checkout cannot execute all 75 tests without
the extracted dataset. Synthetic fixtures are required
for independent continuous integration checks.

---

## DEC-016 — SQLite Database Architecture

Date: 26 December 2026
Status: Accepted

### Decision

Use SQLite as the primary relational database for the
initial RetailMind AI prototype.

### Rationale

SQLite provides lightweight, serverless relational storage
with SQL support, transaction management and minimal
configuration requirements.

It is suitable for development on an 8 GB RAM laptop.

### Trade-off

Concurrent write operations are limited. A future multi-user
deployment may require PostgreSQL.

---

## DEC-017 — Database-Level Data Integrity

Date: 26 December 2026
Status: Accepted

### Decision

Implement SQLite STRICT tables, primary keys, NOT NULL
constraints and CHECK constraints.

Enable foreign key enforcement on every database connection.

### Rationale

Database constraints provide an additional layer of
validation when records are inserted or modified.

### Trade-off

Changes to business validation rules may require
database schema migrations.

---

## DEC-018 — Transactional ETL Pipeline

Date: 26 December 2026
Status: Accepted

### Decision

Separate product ingestion into extraction, transformation
and loading functions.

Execute database writes within a transaction.

### Rationale

This approach improves maintainability and prevents partial
data insertion when database operations fail.

### Validation

Automated tests verified successful ingestion, invalid input
rejection and transaction rollback.

---

## DEC-019 — Idempotent Product Ingestion

Date: 26 December 2026
Status: Accepted

### Decision

Use SQLite UPSERT with SKU as the conflict identifier.

Insert new products, update modified records and leave
unchanged records untouched.

### Rationale

Repeated ingestion of identical input should preserve
the existing database state without creating duplicates.

### Trade-off

The product master stores current product attributes.
Historical sales and purchase prices must be preserved
separately for accurate historical analysis.

---

## DEC-020 — SQL and Python Financial Reconciliation

Date: 26 December 2026
Status: Accepted

### Decision

Implement financial calculations in SQL and compare
their results against the Python financial analytics module.

### Rationale

Independent calculations help identify inconsistencies
in business rules, arithmetic and rounding.

### Validation

The five-product simulated dataset produced matching
gross profit, gross margin and markup results.

Category aggregation was additionally tested using
a temporary multi-product category.

### Limitation

Matching results on the current test cases do not
guarantee identical rounding for every possible input.

---

## DEC-021 — Isolated Database Testing

Date: 26 December 2026
Status: Accepted

### Decision

Use temporary SQLite databases and pytest fixtures
for automated database and ingestion tests.

### Rationale

Independent test databases prevent test operations from
modifying application records and improve repeatability.

### Trade-off

Separate integration checks are still needed to verify
the persistent application database.