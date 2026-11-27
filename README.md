# Retail Inventory Optimization & Sales Analytics Dashboard

## 📌 Project Overview
This project focuses on analyzing retail sales and inventory data to help businesses optimize stock levels, reduce understock and overstock situations, and improve revenue-driven decision-making.  
The solution combines *Python for data cleaning and analysis, **SQL for structured querying, and **Power BI for interactive dashboards* connected to a MySQL database.

The project simulates a real-world retail analytics workflow from raw data to executive-ready insights.

---

## 🧩 Business Problem
Retail businesses often face challenges such as:
- Overstocking slow-moving products, increasing holding costs
- Understocking high-demand products, leading to lost sales
- Lack of visibility into category-wise and region-wise performance
- Difficulty tracking inventory health alongside sales trends

### Key Questions Addressed:
- Which categories and regions generate the highest revenue?
- Where is inventory at risk of understock or overstock?
- How do sales trends vary over time?
- Which products or categories require restocking attention?

---

## 🛠 Tools & Technologies Used

| Tool | Purpose |
|----|----|
| Python (Pandas, NumPy, Matplotlib) | Data cleaning, transformation, and exploratory analysis |
| MySQL | Structured data storage and analytical querying |
| SQL | Aggregations, trend analysis, inventory risk analysis |
| Power BI | Interactive dashboard and KPI visualization |
| GitHub | Version control and project documentation |

---

## 📁 Project Structure
``` 
retail-inventory-optimization-analytics/
│
├── data/
│   ├── raw/
│   │   └── retail_inventory_raw.csv
│   └── processed/
│       └── cleaned_retail_inventory_mysql.csv
│
├── notebooks/
│   └── retail_inventory_analysis.ipynb
│
├── sql/
│   └── retail_inventory_analysis.sql
│
├── powerbi/
│   └── retail_inventory_dashboard.pbix
│
├── screenshots/
│   └── dashboard_overview1.png
│
├── README.md

```

## 🔄 Data Pipeline

1. *Raw CSV Dataset*
   - Retail inventory and sales data
2. *Python Data Cleaning*
   - Date format standardization
   - Handling missing and invalid values
   - Feature validation for inventory metrics
3. *Export Cleaned Data*
   - MySQL-ready CSV file
4. *MySQL Database*
   - Table creation and indexing
   - Data import and validation
5. *SQL Analysis*
   - Revenue, inventory status, category performance
6. *Power BI Dashboard*
   - Live connection to MySQL
   - KPI-driven visualization

---

## 🧪 Python Analysis Highlights
- Cleaned and standardized date fields for database compatibility
- Verified inventory metrics such as stock levels and reorder points
- Performed exploratory analysis on:
  - Units sold
  - Inventory levels
  - Revenue distribution
- Prepared analytics-ready dataset for SQL and BI usage

---

## 🗄 SQL Analysis Highlights
- Monthly and category-wise revenue aggregation
- Inventory status distribution (Understock / Optimal / Overstock)
- Top-performing categories and regions
- Inventory risk identification using reorder logic

Example:
```sql
SELECT category, SUM(revenue) AS total_revenue
FROM retail_inventory
GROUP BY category
ORDER BY total_revenue DESC;

```

---

## 📊 Power BI Dashboard Features

### KPI Cards
- *Total Revenue* – Overall sales value generated
- *Total Units Sold* – Total quantity of products sold
- *Inventory Stock Quantity* – Current stock held across all categories
- *Restocking Cost* – Estimated cost required to replenish understocked items

### Visuals
- *Revenue by Category (Bar Chart)* – Identifies top-performing product categories
- *Units Sold by Region (Donut Chart)* – Highlights regional demand distribution
- *Inventory Status Distribution* – Displays understock, optimal, and overstock conditions
- *Product/Category Inventory Table* – Detailed view with conditional formatting for stock and sales

### Interactivity
- Slicers for *Year, Month, Region, Category, and Inventory Status*
- Consistent dark theme with KPI-aligned color palette
- Optimized layout designed for executive-level readability and quick insights

---

## 📊 Power BI Dashboard Preview
![Dashboard Overview](screenshots/dashboard_overview1.png)

---

## 🔍 Key Insights
- *Top 3 product categories contributed ~65–70% of total revenue*, indicating a strong revenue concentration and clear prioritization areas for inventory planning.
- *Approximately 30% of regions showed understock risk*, where units sold consistently exceeded available inventory, highlighting potential lost sales opportunities.
- *Overstock conditions were identified in ~20–25% of inventory records*, primarily within low-demand categories, increasing inventory holding costs.
- *Inventory turnover was significantly higher (1.4×–1.6×)* in high-demand categories compared to slow-moving products.
- Aligning sales performance with inventory levels enabled *better stock allocation*, reducing unnecessary restocking while improving availability for high-demand items.
---

## 📈 Learning Outcomes
- Built an end-to-end analytics project simulating real-world business workflows
- Strengthened skills in Python-based data preparation and SQL-driven analysis
- Gained hands-on experience with Power BI dashboard design, DAX measures, and performance optimization
- Developed the ability to translate raw data into meaningful, business-focused insights
- Improved data storytelling and dashboard structuring for stakeholders and decision-makers

---

## 👤 Author
*Rituraj Singh*  
Aspiring Data Analyst  

*Skills:* Python | SQL | Power BI | Excel | Data Analytics