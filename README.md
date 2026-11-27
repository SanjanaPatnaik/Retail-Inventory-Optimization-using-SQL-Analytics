# Retail Inventory Optimization & SQL Analytics

## 📌 Project Overview
This project analyzes retail sales and inventory data to optimize stock levels, flag understock and overstock risks, and support data-driven restocking and revenue decisions.

The workflow combines **Python** for data cleaning and validation, **SQL** (MySQL & SQLite) for structured performance and inventory risk analysis, and **Power BI** for executive dashboarding.

---

## 🎯 Core Capabilities
- **Python Data Preparation:** Standardized `DD-MM-YYYY` dates into ISO `YYYY-MM-DD`, handled missing values and duplicates, and verified inventory/pricing metrics (clamping negative demand forecasts and validating `units_sold <= inventory_level`).
- **SQL Business Performance Analysis:** Built SQL queries for monthly revenue trends, category performance, regional trends, category-by-region breakdowns, discount/weather/holiday impacts, and store-level rankings.
- **Reorder-Point & Risk Optimization:** Applied reorder-point logic (`reorder_point = demand_forecast * 1.2`, representing forecast demand + 20% safety stock) to classify records into **Understock**, **Optimal**, and **Overstock**, and quantify restock unit gaps.

---

## 🛠 Tools & Technologies
| Tool | Purpose |
|----|----|
| Python (`pandas`, `numpy`) | Data cleaning, date standardization, metric verification, feature engineering |
| SQL (`MySQL` / `SQLite`) | Monthly revenue, category/regional trends, reorder-point risk & restocking queries |
| Power BI | Interactive KPI dashboard and slicers (`power bi/retail_inventory_dashboard.pbix`) |
| Git & GitHub | Version control and project documentation |

---

## 📁 Project Structure
```text
retail-inventory-optimization-analytics/
├── data/
│   ├── raw/
│   │   └── retail_inventory.csv
│   ├── cleaned_retail_inventory.csv
│   └── processed/
│       └── cleaned_retail_inventory_mysql.csv
├── notebooks/
│   └── retail_inventory_analysis.ipynb
├── scripts/
│   ├── prepare_data.py
│   └── run_sql_analysis.py
├── sql/
│   └── retail_inventory_analysis.sql
├── power bi/
│   └── retail_inventory_dashboard.pbix
├── screenshots/
│   └── dashboard_overview1.png
└── README.md
```

---

## 🚀 How to Run Locally (No Extra SQL Extension Required)

1. **Prepare & validate the dataset with Python:**
   ```bash
   python3 scripts/prepare_data.py
   ```
   Reads `data/raw/retail_inventory.csv` (`73,100` rows), standardizes dates, checks nulls/duplicates, validates inventory metrics, computes `reorder_point`, `inventory_status`, and `revenue`, and writes the cleaned CSVs.

2. **Run the SQL analytics locally using Python's built-in `sqlite3`:**
   ```bash
   python3 scripts/run_sql_analysis.py
   ```
   Loads `data/processed/cleaned_retail_inventory_mysql.csv` into a local SQLite database (`data/processed/retail_inventory.db`) and prints query outputs for monthly revenue, category & regional trends, inventory risk distribution, and top restocking priorities.

3. **Using MySQL directly (optional):**
   Import `data/processed/cleaned_retail_inventory_mysql.csv` into MySQL and run `sql/retail_inventory_analysis.sql` in MySQL CLI or MySQL Workbench.

---

## 🗄 Reorder-Point & SQL Highlights
- **Reorder-Point Rule:**
  - `Understock`: `inventory_level < reorder_point`
  - `Overstock`: `inventory_level > reorder_point * 1.5`
  - `Optimal`: `reorder_point <= inventory_level <= reorder_point * 1.5`
- **Verified Dataset Metrics (`73,100` records, `2022-01-01` to `2024-01-01`):**
  - **Total Revenue:** `$550,228,884.91` across `9,975,582` units sold
  - **Inventory Status Breakdown:** `53.45%` Overstock (`39,070`), `27.32%` Optimal (`19,972`), `19.23%` Understock (`14,058`)
  - **Top Categories by Revenue:** Furniture (`$111.51M`), Groceries (`$110.98M`), Clothing (`$109.65M`), Toys (`$109.64M`), Electronics (`$108.44M`)
  - **Top Regions by Revenue:** East (`$138.71M`), South (`$138.48M`), North (`$137.26M`), West (`$135.78M`)

---

## 📊 Power BI Dashboard Preview
![Dashboard Overview](screenshots/dashboard_overview1.png)

---

## 👤 Author
**Sanjana Patnaik**  
Skills: Python | SQL | Power BI | Data Analytics
