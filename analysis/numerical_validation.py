import pyarrow.parquet as pq


file_path = "data/private/freshretailnet/train.parquet"

parquet_file = pq.ParquetFile(file_path)

columns = [
    "sale_amount",
    "discount",
    "stock_hour6_22_cnt",
    "holiday_flag",
    "activity_flag",
    "avg_humidity",
    "precpt"
]

issues = {
    "Negative Sales": 0,
    "Discount Outside Expected Range": 0,
    "Invalid Stockout Hours": 0,
    "Invalid Holiday Flag": 0,
    "Invalid Activity Flag": 0,
    "Humidity Outside Expected Range": 0,
    "Negative Precipitation": 0
}

total_rows = 0

for batch in parquet_file.iter_batches(
    batch_size=50000,
    columns=columns
):
    df = batch.to_pandas()

    total_rows += len(df)

    issues["Negative Sales"] += int(
        (df["sale_amount"] < 0).sum()
    )

    issues["Discount Outside Expected Range"] += int(
        (~df["discount"].between(0, 1)).sum()
    )

    issues["Invalid Stockout Hours"] += int(
        (~df["stock_hour6_22_cnt"].between(0, 16)).sum()
    )

    issues["Invalid Holiday Flag"] += int(
        (~df["holiday_flag"].isin([0, 1])).sum()
    )

    issues["Invalid Activity Flag"] += int(
        (~df["activity_flag"].isin([0, 1])).sum()
    )

    issues["Humidity Outside Expected Range"] += int(
        (~df["avg_humidity"].between(0, 100)).sum()
    )

    issues["Negative Precipitation"] += int(
        (df["precpt"] < 0).sum()
    )


print("=" * 50)
print("RetailMind AI - Numerical Validation")
print("=" * 50)

print(f"Total Records: {total_rows:,}")

for issue, count in issues.items():
    percentage = (count / total_rows) * 100

    print(f"{issue}: {count:,} ({percentage:.4f}%)")

parquet_file.close()