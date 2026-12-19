# RetailMind AI | FreshRetailNet-50K data quality report

**Balakrishnan Premnath · Week 1, Day 2 · 19 December 2026**

Stockouts affected **44.27% of store-product days** and accounted for **19.88% of monitored product hours**. All daily stockout counts matched the hourly records. The distinction matters for forecasting because a product can sell out for part of a day and still record sales.

## Scope

The local analysis covered the training split of [FreshRetailNet-50K by Dingdong-Inc](https://huggingface.co/datasets/Dingdong-Inc/FreshRetailNet-50K), licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The evaluation split was excluded. This report summarizes the Windows validation runs.

Each row represents one product in one store on one date. The training file contains 4,500,000 rows and 19 columns across 18 cities, 898 stores and 865 products. All 50,000 observed store-product combinations have 90 daily records from 28 March through 25 June 2024.

## Stockout measures

The monitoring window includes 06:00 through 21:59. Each row contributes 16 product hours. Two products unavailable in the same store for one hour contribute two product hours.

| Measure | Calculation | Result |
|---|---|---:|
| Share of monitored product hours unavailable | 14,311,536 / 72,000,000 | 19.8771% |
| Share of store-product days with at least one stockout hour | 1,992,006 / 4,500,000 | 44.2668% |
| Mean unavailable hours per affected store-product day | 14,311,536 / 1,992,006 | 7.18 hours |

The last measure adds all unavailable hours within an affected day. Separate stockout periods can contribute to the same total.

## Validation evidence

| Check | Observed result |
|---|---|
| Top-level completeness | Zero missing values in all 19 columns |
| Unique key | Zero repeated combinations of store_id, product_id and dt |
| Calendar | Zero invalid dates and zero internal date gaps |
| Numeric checks | No negative daily sales or precipitation. All stockout counts, binary flags and humidity values passed their range checks. |
| Discount screening | 34 values above 1 across six stores, all for product 37 |
| Hourly sales | All 4,500,000 lists had 24 entries. No missing or negative values. All sums matched daily normalized sales within an absolute tolerance of 0.000001. |
| Hourly stock status | All 4,500,000 lists had 24 binary entries. Summing positions 6 through 21 reproduced every daily stockout count. |

## Decisions and limitations

- Preserve the 34 unusual discount multipliers and flag them for review. Values ranged from 1.019 to 1.088. Their cause remains unconfirmed.
- Keep the source file unchanged. The local exception export contains 34 rows and stays outside Git.
- Forecast normalized sales. Stockouts can hide unmet demand, so the observed stockout rate cannot determine lost sales or lost revenue.
- Keep simulated LKR purchasing scenarios separate. The source does not establish physical pack quantities or Sri Lankan demand.
- Use only information available at the forecast cutoff. Future realized stockout hours would leak information into a forecast.

## Reproduce the checks

Place the training file at `data/private/freshretailnet/train.parquet`. Run the following in PowerShell from the project root with the project environment installed. The recorded environment used Python 3.12.10, pandas 3.1.2 and PyArrow 26.0.1.

```powershell
.\.venv\Scripts\python.exe .\analysis\inspect_dataset.py
.\.venv\Scripts\python.exe .\analysis\data_quality.py
.\.venv\Scripts\python.exe .\analysis\duplicate_check.py
.\.venv\Scripts\python.exe .\analysis\numerical_validation.py
.\.venv\Scripts\python.exe .\analysis\discount_analysis.py
.\.venv\Scripts\python.exe .\analysis\hourly_validation.py
.\.venv\Scripts\python.exe .\analysis\stockout_validation.py
```
