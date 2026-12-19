import pyarrow.parquet as pq


file_path = "data/private/freshretailnet/train.parquet"

parquet_file = pq.ParquetFile(file_path)

total_rows = 0
missing_values = {}
unique_stores = set()
unique_products = set()
unique_cities = set()

columns = parquet_file.schema_arrow.names

for batch in parquet_file.iter_batches(
    batch_size=10000,
    columns=columns
):
    df = batch.to_pandas()

    total_rows += len(df)

    unique_stores.update(df["store_id"].dropna().unique())
    unique_products.update(df["product_id"].dropna().unique())
    unique_cities.update(df["city_id"].dropna().unique())

    for column in columns:
        missing_values[column] = (
            missing_values.get(column, 0)
            + int(df[column].isna().sum())
        )

    print(f"Processed: {total_rows:,} rows")
    print(f"Total Columns: {len(columns)}")


print("\n" + "=" * 50)
print("RetailMind AI - Data Quality Report")
print("=" * 50)

print(f"Total Rows: {total_rows:,}")
print(f"Unique Cities: {len(unique_cities)}")
print(f"Unique Stores: {len(unique_stores)}")
print(f"Unique Products: {len(unique_products)}")

print("\nMissing Values")

for column, count in missing_values.items():
    percentage = (count / total_rows) * 100
    print(f"{column}: {count:,} ({percentage:.4f}%)")

parquet_file.close()