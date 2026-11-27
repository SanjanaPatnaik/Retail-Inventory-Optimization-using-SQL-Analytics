"""Prepare and validate retail inventory datasets for SQL analytics and BI."""

from pathlib import Path
import numpy as np
import pandas as pd


ROOT_DIR = Path(__file__).resolve().parent.parent
RAW_PATH = ROOT_DIR / "data" / "raw" / "retail_inventory.csv"
CLEANED_PATH = ROOT_DIR / "data" / "cleaned_retail_inventory.csv"
PROCESSED_PATH = ROOT_DIR / "data" / "processed" / "cleaned_retail_inventory_mysql.csv"


def classify_inventory_status(df: pd.DataFrame) -> pd.Series:
    """Classify rows as Understock, Overstock, or Optimal using reorder-point logic."""
    conditions = [
        df["inventory_level"] < df["reorder_point"],
        df["inventory_level"] > df["reorder_point"] * 1.5,
    ]
    choices = ["Understock", "Overstock"]
    return pd.Series(
        np.select(conditions, choices, default="Optimal"),
        index=df.index,
    )


def prepare_retail_data(raw_path: Path = RAW_PATH) -> pd.DataFrame:
    """Load raw retail data, standardize dates, handle missing values, and verify metrics."""
    df = pd.read_csv(raw_path)
    initial_rows = len(df)

    # 1. Standardize column names
    df.columns = df.columns.str.strip().str.lower().str.replace(" ", "_", regex=False)

    # 2. Standardize dates (raw dataset uses DD-MM-YYYY)
    parsed_dates = pd.to_datetime(df["date"], format="%d-%m-%Y", errors="coerce")
    fallback_mask = parsed_dates.isna()
    if fallback_mask.any():
        parsed_dates.loc[fallback_mask] = pd.to_datetime(
            df.loc[fallback_mask, "date"], dayfirst=True, errors="coerce"
        )
    df["date"] = parsed_dates

    # 3. Handle missing values and duplicates
    nulls_before = int(df.isna().sum().sum())
    df = df.dropna(subset=["date", "store_id", "product_id"]).copy()

    numeric_cols = [
        "inventory_level",
        "units_sold",
        "units_ordered",
        "demand_forecast",
        "price",
        "discount",
        "holiday",
        "competitor_pricing",
    ]
    for col in numeric_cols:
        if df[col].isna().any():
            df[col] = df[col].fillna(df[col].median())

    categorical_cols = ["category", "region", "weather_condition", "seasonality"]
    for col in categorical_cols:
        df[col] = df[col].astype(str).str.strip()
        if df[col].isna().any():
            df[col] = df[col].fillna("Unknown")

    before_dedup = len(df)
    df = df.drop_duplicates().copy()
    duplicates_removed = before_dedup - len(df)

    # 4. Verify and clean inventory & pricing metrics
    neg_forecast_count = int((df["demand_forecast"] < 0).sum())
    df["demand_forecast"] = df["demand_forecast"].clip(lower=0)

    for col in ["inventory_level", "units_sold", "units_ordered", "price", "competitor_pricing"]:
        df[col] = df[col].clip(lower=0)
    df["discount"] = df["discount"].clip(lower=0, upper=100)

    assert (df["inventory_level"] >= 0).all(), "Negative inventory_level found"
    assert (df["units_sold"] >= 0).all(), "Negative units_sold found"
    assert (df["units_sold"] <= df["inventory_level"]).all(), "units_sold exceeds inventory_level"
    assert (df["price"] >= 0).all(), "Negative price found"
    assert df["date"].notna().all(), "Null dates remain after cleaning"

    # 5. Feature engineering: time fields, reorder point, inventory status, revenue
    df["year"] = df["date"].dt.year.astype(int)
    df["month"] = df["date"].dt.month.astype(int)
    df["years_month"] = df["date"].dt.to_period("M").astype(str)
    df["date"] = df["date"].dt.strftime("%Y-%m-%d")

    # Reorder point = demand forecast + 20% safety stock
    df["reorder_point"] = (df["demand_forecast"] * 1.2).round(2)
    df["inventory_status"] = classify_inventory_status(df)
    df["revenue"] = (df["price"] * df["units_sold"]).round(2)

    print(f"Loaded {initial_rows:,} raw rows -> {len(df):,} cleaned rows")
    print(f"Null values detected: {nulls_before} | Duplicates removed: {duplicates_removed}")
    print(f"Negative demand_forecast clamped to 0: {neg_forecast_count}")
    print("Inventory status distribution:")
    print(df["inventory_status"].value_counts().to_string())
    return df


def main() -> None:
    df = prepare_retail_data()
    CLEANED_PATH.parent.mkdir(parents=True, exist_ok=True)
    PROCESSED_PATH.parent.mkdir(parents=True, exist_ok=True)

    df.to_csv(CLEANED_PATH, index=False)
    df.to_csv(PROCESSED_PATH, index=False)
    print(f"Saved cleaned CSVs to:\n- {CLEANED_PATH}\n- {PROCESSED_PATH}")


if __name__ == "__main__":
    main()
