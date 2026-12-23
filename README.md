# Retail Sales & Profitability Analysis (End-to-End 15-Step Data Analytics Project)

An end-to-end retail sales and profitability analysis built on the **real Superstore Sales dataset (`9,994` raw rows × `21` columns)** following all 15 steps of the Data Analytics workflow — combining **SQL, Python, Excel, and Power BI**.

![Executive Dashboard](images/executive_dashboard.png)

## Business Problem
Why do retail product margins vary widely across sub-categories, and how does discounting erode profitability?

## Key Verified Results
| Metric | Value |
| :--- | :--- |
| **Raw Order Rows** | `9,994` |
| **Duplicates Removed (SQL & Pandas)** | `1` (`9,993` clean rows) |
| **Total Sales** | `$2,296,919.49` |
| **Total Profit** | `$286,409.08` |
| **Overall Profit Margin** | `12.47%` |
| **Loss-Making Order Rows** | `1,870` (`18.71%`) |
| **Average Discount** | `15.62%` |
| **Avg Profit (Discount ≤ 20%)** | `+$49.04` |
| **Avg Profit (Discount > 20%)** | `-$97.24` |
| **SQL vs Pandas Validation** | `100% Match ($0.000000 diff)` |

## Top Insights & Business Recommendations
1. **Discount Threshold Cliff:** Orders discounted above **20%** (`1,392` rows) average **-$97.24** profit, compared to **+$49.04** for orders at or below 20%.
2. **Primary Margin Drags:** **Tables** (`-8.56%` margin, `-$17,725.48` loss), **Bookcases** (`-3.02%`, `-$3,472.56`), and **Supplies** (`-2.55%`, `-$1,189.10`) drive disproportionate losses.
3. **Top Profit Drivers:** **Copiers** (`$55,617.82`), **Phones** (`$44,515.73`), and **Accessories** (`$41,936.64`) lead total profit, while **Labels** (`44.42%`), **Paper** (`43.39%`), and **Envelopes** (`42.27%`) lead margin %.
4. **Action Plan:** Enforce a **20% discount cap** (require manager approval above 20%), reprice or bundle Tables & Bookcases, shift promotional spend toward high-margin sub-categories, and monitor weekly KPIs (alert if Weekly Margin < 5% or Avg Discount > 18%).

## Repository Structure
```text
retail-sales-profitability-analysis/
├── README.md                                          # Project documentation & findings
├── requirements.txt                                   # Python dependencies
├── .gitignore                                         # Standard Python/Jupyter ignore rules
├── data/
│   ├── superstore_raw.csv                             # Raw Superstore dataset (9,994 rows)
│   ├── superstore_cleaned.csv                         # Cleaned & feature-engineered dataset (9,993 rows)
│   ├── kpi_summary.csv                                # Exported executive KPIs
│   └── subcategory_profitability.csv                  # Sub-category profitability table
├── sql/
│   └── retail_sales_profitability_analysis.sql        # Deduplication CTE, KPIs, & validation queries
├── notebooks/
│   └── 01_retail_sales_profitability_15_steps.ipynb   # Executed 15-step Jupyter Notebook
├── scripts/
│   └── run_analysis.py                                # Reproducible end-to-end Python pipeline
├── excel/
│   └── Retail_Sales_Profitability_Verification.xlsx   # Live-formula Excel verification workbook
├── powerbi/
│   └── DAX_Measures_and_Dashboard_Guide.md            # Power BI data model & DAX measures
└── images/
    └── executive_dashboard.png                        # 4-panel Matplotlib executive dashboard
```

## How to Run Locally
```bash
pip install -r requirements.txt
python scripts/run_analysis.py
```

## Author
**Amarender Kasturi** — Data Analyst Portfolio Project
