import numpy as np
import pyarrow.parquet as pq


file_path = "data/private/freshretailnet/train.parquet"

parquet_file = pq.ParquetFile(file_path)

columns = [
    "hours_stock_status",
    "stock_hour6_22_cnt"
]

total_rows = 0
invalid_length = 0
invalid_status_values = 0
compared_rows = 0
stockout_mismatches = 0
total_stockout_hours = 0
stockout_records = 0

for batch in parquet_file.iter_batches(
    batch_size=10000,
    columns=columns
):
    df = batch.to_pandas()

    total_rows += len(df)

    valid_length = df["hours_stock_status"].str.len().eq(24)

    invalid_length += int((~valid_length).sum())

    valid_df = df.loc[valid_length]

    if valid_df.empty:
        continue

    hourly_status = np.stack(
        valid_df["hours_stock_status"].to_numpy()
    )

    recorded_hours = valid_df[
        "stock_hour6_22_cnt"
    ].to_numpy()

    valid_status = np.isin(hourly_status, [0, 1])

    invalid_status_values += int((~valid_status).sum())

    valid_rows = valid_status.all(axis=1)

    business_hours = hourly_status[valid_rows, 6:22]

    calculated_hours = business_hours.sum(axis=1)

    recorded_hours = recorded_hours[valid_rows]

    stockout_mismatches += int(
        (calculated_hours != recorded_hours).sum()
    )

    compared_rows += len(calculated_hours)

    total_stockout_hours += int(calculated_hours.sum())

    stockout_records += int(
        (calculated_hours > 0).sum()
    )


parquet_file.close()

print("=" * 55)
print("RetailMind AI - Stockout Validation")
print("=" * 55)

print(f"Total Records: {total_rows:,}")
print(f"Invalid Hourly Length: {invalid_length:,}")
print(f"Invalid Status Values: {invalid_status_values:,}")
print(f"Compared Records: {compared_rows:,}")
print(f"Stockout Mismatches: {stockout_mismatches:,}")
print(f"Total Stockout Hours: {total_stockout_hours:,}")
print(f"Records With Stockouts: {stockout_records:,}")

if compared_rows > 0:
    consistency = (
        (compared_rows - stockout_mismatches)
        / compared_rows
    ) * 100

    stockout_rate = (
        total_stockout_hours / (compared_rows * 16)
    ) * 100

    affected_rate = (
        stockout_records / compared_rows
    ) * 100

    print(f"Stockout Consistency: {consistency:.6f}%")
    print(f"Stockout Hour Rate: {stockout_rate:.4f}%")
    print(f"Affected Record Rate: {affected_rate:.4f}%")