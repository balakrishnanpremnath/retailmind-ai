import pandas as pd
import pyarrow.parquet as pq


file_path = "data/private/freshretailnet/train.parquet"

output_path = "data/private/freshretailnet/discount_anomalies.csv"

parquet_file = pq.ParquetFile(file_path)

columns = [
    "store_id",
    "product_id",
    "dt",
    "sale_amount",
    "discount"
]

anomalies = []
total_rows = 0

for batch in parquet_file.iter_batches(
    batch_size=50000,
    columns=columns
):
    df = batch.to_pandas()

    total_rows += len(df)

    df["discount_anomaly"] = (
        (df["discount"] < 0) |
        (df["discount"] > 1)
    ).astype(int)

    unusual = df.loc[df["discount_anomaly"] == 1]

    if not unusual.empty:
        anomalies.append(unusual.copy())


parquet_file.close()

print("=" * 50)
print("RetailMind AI - Discount Investigation")
print("=" * 50)

print(f"Total Records Processed: {total_rows:,}")

if anomalies:
    result = pd.concat(anomalies, ignore_index=True)

    print("Total Flagged Records:", len(result))

    print("\nDiscount Statistics")
    print(result["discount"].describe())

    print("\nUnique Discount Values")
    print(result["discount"].value_counts())

    print("\nAffected Stores:", result["store_id"].nunique())
    print("Affected Products:", result["product_id"].nunique())

    print("\nFlagged Records")
    print(result.to_string(index=False))

    result.to_csv(output_path, index=False)

    print("\nAnomaly report exported successfully.")
    print("Saved to:", output_path)

else:
    print("No discount anomalies detected.")