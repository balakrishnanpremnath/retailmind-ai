import pyarrow.parquet as pq


file_path = "data/private/freshretailnet/train.parquet"

parquet_file = pq.ParquetFile(file_path)

print("=" * 50)
print("RetailMind AI - Dataset Inspection")
print("=" * 50)

print("Total Rows:", parquet_file.metadata.num_rows)
print("Total Columns:", len(parquet_file.schema_arrow))
print("Row Groups:", parquet_file.num_row_groups)

print("\nColumn Names and Data Types")
print("-" * 50)

print(parquet_file.schema_arrow)

print("\nFirst 5 Records")
print("-" * 50)

sample = next(parquet_file.iter_batches(batch_size=5))

df = sample.to_pandas()

print(df.to_string(index=False))

print("\nSales and Stockout Analysis")
print("-" * 50)

selected_columns = [
    "dt",
    "store_id",
    "product_id",
    "sale_amount",
    "stock_hour6_22_cnt",
    "discount"
]

print(df[selected_columns].to_string(index=False))

print("\nSample Statistics")
print("-" * 50)

print("Sample Rows:", len(df))
print("Total Normalized Sales:", df["sale_amount"].sum())
print("Average Normalized Sales:", df["sale_amount"].mean())
print("Total Stockout Hours:", df["stock_hour6_22_cnt"].sum())

parquet_file.close()