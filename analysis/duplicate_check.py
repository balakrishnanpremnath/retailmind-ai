import sqlite3
import pyarrow.parquet as pq


file_path = "data/private/freshretailnet/train.parquet"

parquet_file = pq.ParquetFile(file_path)

connection = sqlite3.connect("")

connection.execute("""
    CREATE TABLE sales_keys (
        store_id INTEGER NOT NULL,
        product_id INTEGER NOT NULL,
        dt TEXT NOT NULL,
        PRIMARY KEY (store_id, product_id, dt)
    ) WITHOUT ROWID
""")

columns = ["store_id", "product_id", "dt"]

total_rows = 0

for batch in parquet_file.iter_batches(
    batch_size=50000,
    columns=columns
):
    df = batch.to_pandas()

    connection.executemany(
        "INSERT OR IGNORE INTO sales_keys VALUES (?, ?, ?)",
        df.itertuples(index=False, name=None)
    )

    total_rows += len(df)

    print(f"Processed: {total_rows:,} rows")


unique_rows = connection.execute(
    "SELECT COUNT(*) FROM sales_keys"
).fetchone()[0]

duplicate_rows = total_rows - unique_rows

duplicate_percentage = (
    duplicate_rows / total_rows
) * 100

print("\n" + "=" * 50)
print("RetailMind AI - Duplicate Analysis")
print("=" * 50)

print(f"Total Records: {total_rows:,}")
print(f"Unique Keys: {unique_rows:,}")
print(f"Duplicate Key Rows: {duplicate_rows:,}")
print(f"Duplicate Percentage: {duplicate_percentage:.4f}%")

print("\n" + "=" * 50)
print("RetailMind AI - Time Series Analysis")
print("=" * 50)

date_summary = connection.execute("""
    SELECT
        MIN(dt),
        MAX(dt),
        COUNT(DISTINCT dt)
    FROM sales_keys
""").fetchone()

print("Start Date:", date_summary[0])
print("End Date:", date_summary[1])
print("Unique Dates:", date_summary[2])


invalid_dates = connection.execute("""
    SELECT COUNT(*)
    FROM sales_keys
    WHERE DATE(dt, '+0 days') IS NOT dt
""").fetchone()[0]

print("Invalid Dates:", invalid_dates)


if invalid_dates == 0:
    series_summary = connection.execute("""
        WITH series AS (
            SELECT
                store_id,
                product_id,
                COUNT(*) AS actual_days,
                CAST(
                    JULIANDAY(MAX(dt)) -
                    JULIANDAY(MIN(dt)) + 1
                    AS INTEGER
                ) AS expected_days
            FROM sales_keys
            GROUP BY store_id, product_id
        )
        SELECT
            COUNT(*),
            MIN(actual_days),
            MAX(actual_days),
            SUM(expected_days - actual_days),
            SUM(
                CASE
                    WHEN actual_days < expected_days THEN 1
                    ELSE 0
                END
            )
        FROM series
    """).fetchone()

    print("Total Store-Product Series:", series_summary[0])
    print("Minimum Recorded Days:", series_summary[1])
    print("Maximum Recorded Days:", series_summary[2])
    print("Total Internal Missing Days:", series_summary[3])
    print("Series With Date Gaps:", series_summary[4])

connection.close()
parquet_file.close()