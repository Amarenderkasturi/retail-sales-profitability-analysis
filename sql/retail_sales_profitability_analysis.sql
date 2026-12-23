-- ============================================================================
-- Project 1: Retail Sales & Profitability Analysis (Real Superstore Dataset)
-- Database: SQLite / Standard ANSI SQL
-- Author: Amarender Kasturi
-- ============================================================================

-- 1. DATA UNDERSTANDING: Row Count & Null Audit
SELECT
    COUNT(*) AS total_raw_rows,
    SUM(CASE WHEN "Order ID" IS NULL THEN 1 ELSE 0 END) AS null_order_id,
    SUM(CASE WHEN "Order Date" IS NULL THEN 1 ELSE 0 END) AS null_order_date,
    SUM(CASE WHEN "Postal Code" IS NULL THEN 1 ELSE 0 END) AS null_postal_code,
    SUM(CASE WHEN Sales IS NULL THEN 1 ELSE 0 END) AS null_sales,
    SUM(CASE WHEN Profit IS NULL THEN 1 ELSE 0 END) AS null_profit
FROM superstore_orders;

-- 2. DATA CLEANING: Detect Exact Duplicates (Excluding Row ID)
WITH ranked_orders AS (
    SELECT
        *,
        ROW_NUMBER() OVER (
            PARTITION BY "Order ID", "Order Date", "Ship Date", "Ship Mode",
                         "Customer ID", "Product ID", Sales, Quantity, Discount, Profit
            ORDER BY "Row ID"
        ) AS rn
    FROM superstore_orders
)
SELECT
    COUNT(*) AS duplicate_rows_found
FROM ranked_orders
WHERE rn > 1;

-- 3. DATA TRANSFORMATION: Clean View with Derived Financial Metrics
DROP VIEW IF EXISTS vw_superstore_clean;
CREATE VIEW vw_superstore_clean AS
WITH deduped AS (
    SELECT
        *,
        ROW_NUMBER() OVER (
            PARTITION BY "Order ID", "Order Date", "Ship Date", "Ship Mode",
                         "Customer ID", "Product ID", Sales, Quantity, Discount, Profit
            ORDER BY "Row ID"
        ) AS rn
    FROM superstore_orders
)
SELECT
    "Row ID",
    "Order ID",
    "Order Date",
    "Ship Date",
    "Ship Mode",
    "Customer ID",
    Segment,
    Region,
    State,
    Category,
    "Sub-Category",
    "Product Name",
    Sales,
    Quantity,
    Discount,
    Profit,
    ROUND(Sales * 1.0 / Quantity, 4) AS unit_price,
    ROUND(Sales - Profit, 4) AS total_cost,
    ROUND((Sales - Profit) * 1.0 / Quantity, 4) AS unit_cost,
    ROUND((Profit * 100.0) / NULLIF(Sales, 0), 2) AS margin_pct
FROM deduped
WHERE rn = 1;

-- 4. EXECUTIVE KPI SUMMARY & VALIDATION TOTALS
SELECT
    COUNT(*) AS clean_order_rows,
    ROUND(SUM(Sales), 2) AS total_sales,
    ROUND(SUM(Profit), 2) AS total_profit,
    ROUND(SUM(Profit) * 100.0 / SUM(Sales), 2) AS overall_profit_margin_pct,
    ROUND(AVG(Discount) * 100.0, 2) AS avg_discount_pct,
    SUM(CASE WHEN Profit < 0 THEN 1 ELSE 0 END) AS loss_making_rows,
    ROUND(SUM(CASE WHEN Profit < 0 THEN 1 ELSE 0 END) * 100.0 / COUNT(*), 2) AS loss_making_pct
FROM vw_superstore_clean;

-- 5. SUB-CATEGORY PROFITABILITY RANKING
SELECT
    Category,
    "Sub-Category",
    COUNT(*) AS order_rows,
    ROUND(SUM(Sales), 2) AS total_sales,
    ROUND(SUM(Profit), 2) AS total_profit,
    ROUND(SUM(Profit) * 100.0 / SUM(Sales), 2) AS profit_margin_pct,
    ROUND(AVG(Discount) * 100.0, 2) AS avg_discount_pct
FROM vw_superstore_clean
GROUP BY Category, "Sub-Category"
ORDER BY profit_margin_pct DESC;

-- 6. DIAGNOSTIC: DISCOUNT TIER IMPACT (> 20% vs <= 20%)
SELECT
    CASE WHEN Discount > 0.20 THEN 'Discount > 20%' ELSE 'Discount <= 20%' END AS discount_tier,
    COUNT(*) AS order_rows,
    ROUND(SUM(Sales), 2) AS total_sales,
    ROUND(SUM(Profit), 2) AS total_profit,
    ROUND(AVG(Profit), 2) AS avg_profit_per_row,
    ROUND(SUM(Profit) * 100.0 / SUM(Sales), 2) AS profit_margin_pct
FROM vw_superstore_clean
GROUP BY discount_tier;
