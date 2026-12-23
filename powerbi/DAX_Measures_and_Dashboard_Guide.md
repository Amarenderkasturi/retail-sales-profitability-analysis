# Power BI Data Model & DAX Measures Guide

## 1. Data Source Setup
1. Open **Power BI Desktop** → **Get Data** → **Text/CSV** → select `data/superstore_cleaned.csv` (`9,993` clean rows).
2. Confirm data types: `Order Date` / `Ship Date` = Date; `Sales`, `Profit`, `Discount`, `unit_price`, `unit_cost`, `margin_pct` = Decimal Number; `Quantity` = Whole Number.
3. Create a dedicated Calendar table (`DimDate = CALENDARAUTO()`) and link `DimDate[Date]` (1) → `superstore_cleaned[Order Date]` (*).

## 2. Core DAX Measures (Copy-Paste Ready)

```dax
Total Sales = SUM(superstore_cleaned[Sales])

Total Profit = SUM(superstore_cleaned[Profit])

Total Cost = SUM(superstore_cleaned[total_cost])

Profit Margin % = DIVIDE([Total Profit], [Total Sales], 0)

Avg Discount % = AVERAGE(superstore_cleaned[Discount])

Total Orders = COUNTROWS(superstore_cleaned)

Loss-Making Orders = CALCULATE(COUNTROWS(superstore_cleaned), superstore_cleaned[Profit] < 0)

Loss-Making Orders % = DIVIDE([Loss-Making Orders], [Total Orders], 0)

Avg Profit (Discount > 20%) =
CALCULATE(
    AVERAGE(superstore_cleaned[Profit]),
    superstore_cleaned[Discount] > 0.20
)

Avg Profit (Discount <= 20%) =
CALCULATE(
    AVERAGE(superstore_cleaned[Profit]),
    superstore_cleaned[Discount] <= 0.20
)
```

## 3. Recommended Dashboard Layout (1 Executive Page)
- **Top KPI Row (5 Cards):** `Total Sales` ($2.30M), `Total Profit` ($286.41K), `Profit Margin %` (12.47%), `Loss-Making Orders %` (18.71%), `Avg Discount %` (15.62%).
- **Left Visual:** Clustered Bar Chart — `Sub-Category` vs `Profit Margin %` (conditional formatting: green > 0%, red < 0%).
- **Right Visual:** Line Chart — `order_month` vs `Total Sales` & `Total Profit`.
- **Bottom Left:** Scatter Chart — `Discount` vs `Profit Margin %` with 20% vertical constant line.
- **Slicers:** `Region`, `Category`, `Segment`, `Order Year`.
