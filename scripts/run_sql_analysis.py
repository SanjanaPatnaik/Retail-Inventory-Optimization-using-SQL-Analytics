"""Execute retail inventory SQL analytics locally using Python's built-in sqlite3."""

from pathlib import Path
import sqlite3
import pandas as pd


ROOT_DIR = Path(__file__).resolve().parent.parent
CSV_PATH = ROOT_DIR / "data" / "processed" / "cleaned_retail_inventory_mysql.csv"
DB_PATH = ROOT_DIR / "data" / "processed" / "retail_inventory.db"


QUERIES = [
    (
        "1. Dataset Overview & Date Range",
        """
        SELECT
            COUNT(*) AS total_rows,
            MIN(date) AS start_date,
            MAX(date) AS end_date,
            ROUND(SUM(revenue), 2) AS total_revenue,
            SUM(units_sold) AS total_units_sold
        FROM retail_inventory;
        """,
    ),
    (
        "2. Monthly Revenue Trend (Last 12 Months)",
        """
        SELECT
            years_month,
            ROUND(SUM(revenue), 2) AS monthly_revenue,
            SUM(units_sold) AS units_sold
        FROM retail_inventory
        GROUP BY years_month
        ORDER BY years_month DESC
        LIMIT 12;
        """,
    ),
    (
        "3. Revenue by Category",
        """
        SELECT
            category,
            ROUND(SUM(revenue), 2) AS category_revenue,
            SUM(units_sold) AS total_units_sold
        FROM retail_inventory
        GROUP BY category
        ORDER BY category_revenue DESC;
        """,
    ),
    (
        "4. Revenue by Region",
        """
        SELECT
            region,
            ROUND(SUM(revenue), 2) AS region_revenue,
            SUM(units_sold) AS total_units_sold
        FROM retail_inventory
        GROUP BY region
        ORDER BY region_revenue DESC;
        """,
    ),
    (
        "5. Category & Region Performance Breakdown (Top 10)",
        """
        SELECT
            region,
            category,
            ROUND(SUM(revenue), 2) AS total_revenue,
            SUM(units_sold) AS total_units_sold
        FROM retail_inventory
        GROUP BY region, category
        ORDER BY total_revenue DESC
        LIMIT 10;
        """,
    ),
    (
        "6. Inventory Risk Distribution (Reorder-Point Logic)",
        """
        SELECT
            CASE
                WHEN inventory_level < reorder_point THEN 'Understock'
                WHEN inventory_level > reorder_point * 1.5 THEN 'Overstock'
                ELSE 'Optimal'
            END AS calculated_status,
            COUNT(*) AS total_records,
            ROUND(100.0 * COUNT(*) / (SELECT COUNT(*) FROM retail_inventory), 2) AS pct_share
        FROM retail_inventory
        GROUP BY calculated_status
        ORDER BY total_records DESC;
        """,
    ),
    (
        "7. Understock & Overstock Counts by Category",
        """
        SELECT
            category,
            SUM(CASE WHEN inventory_level < reorder_point THEN 1 ELSE 0 END) AS understock_records,
            SUM(CASE WHEN inventory_level > reorder_point * 1.5 THEN 1 ELSE 0 END) AS overstock_records,
            SUM(CASE WHEN inventory_level >= reorder_point AND inventory_level <= reorder_point * 1.5 THEN 1 ELSE 0 END) AS optimal_records
        FROM retail_inventory
        GROUP BY category
        ORDER BY understock_records DESC;
        """,
    ),
    (
        "8. Top Restocking Priority Products (Understock Gap)",
        """
        SELECT
            store_id,
            product_id,
            category,
            region,
            ROUND(AVG(inventory_level), 1) AS avg_inventory,
            ROUND(AVG(reorder_point), 1) AS avg_reorder_point,
            ROUND(AVG(reorder_point - inventory_level), 1) AS avg_restock_gap
        FROM retail_inventory
        WHERE inventory_level < reorder_point
        GROUP BY store_id, product_id, category, region
        ORDER BY avg_restock_gap DESC
        LIMIT 10;
        """,
    ),
    (
        "9. Top Performing Stores",
        """
        SELECT
            store_id,
            ROUND(SUM(revenue), 2) AS store_revenue,
            SUM(units_sold) AS total_units_sold
        FROM retail_inventory
        GROUP BY store_id
        ORDER BY store_revenue DESC;
        """,
    ),
]


def load_sqlite(csv_path: Path = CSV_PATH, db_path: Path = DB_PATH) -> sqlite3.Connection:
    """Load cleaned CSV into a local SQLite database for querying."""
    df = pd.read_csv(csv_path)
    conn = sqlite3.connect(db_path)
    df.to_sql("retail_inventory", conn, if_exists="replace", index=False)
    conn.execute("CREATE INDEX IF NOT EXISTS idx_retail_date ON retail_inventory(date);")
    conn.execute("CREATE INDEX IF NOT EXISTS idx_retail_cat_reg ON retail_inventory(category, region);")
    conn.commit()
    return conn


def main() -> None:
    if not CSV_PATH.exists():
        raise FileNotFoundError(
            f"Cleaned dataset not found at {CSV_PATH}. Run scripts/prepare_data.py first."
        )

    conn = load_sqlite()
    try:
        for title, sql in QUERIES:
            print(f"\n=== {title} ===")
            result = pd.read_sql_query(sql, conn)
            print(result.to_string(index=False))
    finally:
        conn.close()


if __name__ == "__main__":
    main()
