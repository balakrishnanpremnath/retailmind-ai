import numpy as np
import pyarrow.parquet as pq


file_path = "data/private/freshretailnet/train.parquet"

parquet_file = pq.ParquetFile(file_path)

columns = ["sale_amount", "hours_sale"]

total_rows = 0
invalid_length = 0
missing_hourly_values = 0
negative_hourly_values = 0
mismatched_sales = 0
compared_rows = 0

for batch in parquet_file.iter_batches(
    batch_size=10000,
    columns=columns
):
    df = batch.to_pandas()

    total_rows += len(df)

    valid_length = df["hours_sale"].str.len().eq(24)

    invalid_length += int((~valid_length).sum())

    valid_df = df.loc[valid_length]

    if valid_df.empty:
        continue

    hourly = np.stack(valid_df["hours_sale"].to_numpy())

    daily = valid_df["sale_amount"].to_numpy()

    missing_hourly_values += int(np.isnan(hourly).sum())

    negative_hourly_values += int((hourly < 0).sum())

    complete = np.isfinite(hourly).all(axis=1)

    hourly_total = hourly[complete].sum(axis=1)

    matches = np.isclose(
        hourly_total,
        daily[complete],
        atol=0.000001,
        rtol=0
    )

    compared_rows += int(complete.sum())

    mismatched_sales += int((~matches).sum())


parquet_file.close()

print("=" * 55)
print("RetailMind AI - Hourly Sales Validation")
print("=" * 55)

print(f"Total Records: {total_rows:,}")
print(f"Invalid Hourly Length: {invalid_length:,}")
print(f"Missing Hourly Values: {missing_hourly_values:,}")
print(f"Negative Hourly Values: {negative_hourly_values:,}")
print(f"Compared Records: {compared_rows:,}")
print(f"Sales Mismatches: {mismatched_sales:,}")

if compared_rows > 0:
    consistency = (
        (compared_rows - mismatched_sales)
        / compared_rows
    ) * 100

    print(f"Sales Consistency: {consistency:.6f}%")