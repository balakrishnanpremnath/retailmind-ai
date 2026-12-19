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