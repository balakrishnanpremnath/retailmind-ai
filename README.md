# RetailMind AI

### AI-Powered Retail Intelligence and Inventory Optimization Platform

RetailMind AI is a data science project designed to help small grocery
retailers make informed purchasing decisions using sales forecasting,
inventory analysis and mathematical optimization.

## Business Problem

Small retailers often face difficulties balancing product availability,
limited purchasing budgets and supplier delivery times.

RetailMind AI aims to answer a practical business question:

> Given a purchasing budget of LKR 100,000, which products should
> a retailer order, in what quantities, and which products are
> at risk of running out before delivery?

## Project Objectives

- Analyse historical sales and inventory patterns.
- Forecast future product sales.
- Identify potential stockouts.
- Calculate replenishment requirements.
- Optimize purchasing decisions under budget constraints.
- Explain individual purchasing recommendations.
- Compare purchasing strategies through historical simulation.
- Generate draft purchase orders for human review.

## Planned Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core application development |
| Pandas | Data processing and analysis |
| NumPy | Numerical computation |
| SQLite | Relational data storage |
| SQL | Business analytics |
| Scikit-learn | Machine learning |
| Google OR-Tools | Mathematical optimization |
| SHAP | Model explainability |
| Streamlit | Interactive dashboard |
| Plotly | Data visualization |
| Pytest | Automated testing |
| GitHub Actions | Continuous integration |

## Initial Project Scope

- Single-store grocery retail environment
- Five-product initial prototype
- Adjustable purchasing budget
- Seven-day inventory review cycle
- Configurable supplier delivery times
- Whole-pack purchasing constraints
- LKR-based financial calculations

## Planned System Workflow

```mermaid
flowchart TD
    A[Sales and Inventory Data] --> B[Data Validation]
    B --> C[Retail Analytics]
    C --> D[Sales Forecasting]
    D --> E[Inventory Analysis]
    E --> F[Budget Optimization]
    F --> G[Explainable Recommendations]
    G --> H[Interactive Dashboard]
    H --> I[Draft Purchase Order]
```

## Evaluation Strategy

Forecasting models will be evaluated using time-based validation,
Mean Absolute Error (MAE) and Weighted Absolute Percentage Error (WAPE).

The proposed purchasing strategy will be compared against a
baseline purchasing policy under identical simulated conditions.

Evaluation metrics will include:

- Stockout days
- Lost sales units
- Order expenditure
- Unused purchasing budget
- Demand fulfilment rate
- Ending inventory

## Data and Privacy

Initial development will use reproducible synthetic retail data.
Simulated results will be clearly identified.

Private business records, sensitive customer information and
credentials will be excluded from the public repository.

## Project Status

Under active development — Week 01 of 14.

- [x] Development environment setup
- [x] Python virtual environment
- [x] Git initialization
- [ ] Sample retail dataset
- [ ] Budget validation
- [ ] Database implementation
- [ ] Retail analytics
- [ ] Sales forecasting
- [ ] Inventory optimization
- [ ] Interactive dashboard
- [ ] Final evaluation

## Author

**Balakrishnan Premnath**

Data Science Undergraduate  
SLTC Research University, Sri Lanka

GitHub: [balakrishnanpremnath](https://github.com/balakrishnanpremnath)