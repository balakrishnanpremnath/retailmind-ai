import pandas as pd
import pyarrow.parquet as pq
from pathlib import Path


file_path = "data/private/freshretailnet/train.parquet"

columns = [
    "store_id",
    "product_id",
    "dt",
    "sale_amount",
    "stock_hour6_22_cnt"
]

selection_cutoff = "2024-05-22"

parquet_file = pq.ParquetFile(file_path)

summaries = []

for batch in parquet_file.iter_batches(
    batch_size=50000,
    columns=columns
):
    df = batch.to_pandas()

    df = df.loc[df["dt"] <= selection_cutoff].copy()

    if df.empty:
        continue

    df["positive_sales_day"] = (
        df["sale_amount"] > 0
    ).astype(int)

    summary = df.groupby(
        ["store_id", "product_id"]
    ).agg(
        recorded_days=("dt", "size"),
        positive_days=("positive_sales_day", "sum"),
        total_sales=("sale_amount", "sum"),
        stockout_hours=("stock_hour6_22_cnt", "sum")
    ).reset_index()

    summaries.append(summary)

parquet_file.close()


product_summary = pd.concat(
    summaries,
    ignore_index=True
)

product_summary = product_summary.groupby(
    ["store_id", "product_id"],
    as_index=False
).sum()


active_products = product_summary.loc[
    (product_summary["recorded_days"] == 56) &
    (product_summary["positive_days"] > 0)
].copy()


store_summary = active_products.groupby(
    "store_id"
).agg(
    product_count=("product_id", "nunique"),
    normalized_sales=("total_sales", "sum"),
    total_stockout_hours=("stockout_hours", "sum"),
    total_product_days=("recorded_days", "sum")
).reset_index()


store_summary["stockout_rate"] = (
    store_summary["total_stockout_hours"]
    / (store_summary["total_product_days"] * 16)
    * 100
)


eligible_stores = store_summary.loc[
    store_summary["product_count"].between(20, 50)
].copy()


eligible_stores["distance_from_target"] = (
    eligible_stores["product_count"] - 30
).abs()


ranked_stores = eligible_stores.sort_values(
    by=["distance_from_target", "store_id"],
    ascending=[True, True]
)


print("=" * 65)
print("RetailMind AI - Store Selection Analysis")
print("=" * 65)

print("Selection Cutoff:", selection_cutoff)
print("Stores With Active Products:", len(store_summary))
print("Eligible Stores:", len(eligible_stores))

print("\nTop 10 Candidate Stores")

print(
    ranked_stores.head(10).to_string(index=False)
)

if ranked_stores.empty:
    raise ValueError("No eligible stores found")


selected_store_id = int(
    ranked_stores.iloc[0]["store_id"]
)

selected_product_ids = sorted(
    active_products.loc[
        active_products["store_id"] == selected_store_id,
        "product_id"
    ].tolist()
)


print("\nSelected Store Details")
print("-" * 60)

print("Store ID:", selected_store_id)
print("Selected Products:", len(selected_product_ids))
print("Product IDs:", selected_product_ids)


selected_table = pq.read_table(
    file_path,
    filters=[
        ("store_id", "=", selected_store_id),
        ("product_id", "in", selected_product_ids)
    ]
)

selected_df = selected_table.to_pandas()

selected_df = selected_df.sort_values(
    by=["dt", "product_id"]
).reset_index(drop=True)


expected_rows = len(selected_product_ids) * 90

if len(selected_df) != expected_rows:
    raise ValueError("Unexpected number of records")


if selected_df.duplicated(
    subset=["store_id", "product_id", "dt"]
).any():
    raise ValueError("Duplicate records detected")


output_folder = Path(
    "data/private/freshretailnet/selected"
)

output_folder.mkdir(
    parents=True,
    exist_ok=True
)

output_path = output_folder / (
    f"store_{selected_store_id}.parquet"
)

selected_df.to_parquet(
    output_path,
    index=False,
    engine="pyarrow"
)


print("\nSelected Dataset Summary")
print("-" * 60)

print("Total Rows:", len(selected_df))
print("Total Columns:", len(selected_df.columns))
print("Unique Products:", selected_df["product_id"].nunique())
print("Unique Stores:", selected_df["store_id"].nunique())
print("Start Date:", selected_df["dt"].min())
print("End Date:", selected_df["dt"].max())
print("Unique Dates:", selected_df["dt"].nunique())
print("Saved to:", output_path)