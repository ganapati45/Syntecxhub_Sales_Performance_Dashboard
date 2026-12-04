# Retail Sales Performance Dashboard — Project Report

## 1. Project overview
This project demonstrates an end-to-end retail sales analysis workflow: data preparation, KPI calculation, exploratory analysis, interactive dashboard design, and communication of business insights.

## 2. Data disclosure and scope
The dataset is synthetically generated for this project. It is not actual Syntecxhub company data, does not represent real customers or transactions, and should not be presented as real business results. Currency is USD. The modeled geography is the United States.

## 3. Objectives
- Summarize sales, profit, order volume, units, and profit margin.
- Compare performance across regions, product categories, and sub-categories.
- Explore sales patterns over time.
- Review the relationship between discount bands and profitability descriptively.
- Present the results in an interactive dashboard.

## 4. Tools and methods
- CSV data files for the synthetic source and cleaned dataset.
- Python and pandas for data checks and descriptive summaries.
- Plotly.js in the browser-based interactive dashboard.
- Power BI DAX measures and a quick-build guide for creating a native `.pbix` report.

## 5. Data preparation
The raw demo dataset contains 8,672 rows. Four exact duplicate rows were removed, leaving 8,668 rows. The cleaned file has 0 missing values. The `Order ID` field is not treated as a unique row key because a single order may include multiple product lines. The reporting date range is 2014-01-01 through 2017-12-31.

## 6. KPI results
| KPI | Result |
|---|---:|
| Total sales | $4,907,003.25 |
| Total profit | $487,927.34 |
| Profit margin | 9.94% |
| Distinct orders | 5,200 |
| Units sold | 34,393 |

## 7. Descriptive findings
- Highest-sales region: **West** ($1,450,284.36).
- Highest-profit region: **West** ($148,556.94).
- Highest-sales category: **Technology** ($2,589,805.86).
- Highest-profit category: **Technology** ($339,947.83).
- Top product by sales: **High-Speed Copier** ($442,667.02).
- Lowest-profit sub-category: **Tables** ($2,332.77).

These findings describe only the synthetic dataset and should not be interpreted as real-company performance.

## 8. Recommendations for a hypothetical retailer
- Review sub-categories with low or negative profit before increasing promotional spend.
- Compare profit alongside revenue when prioritizing products.
- Monitor discount bands and evaluate margin impact before approving large discounts.
- Investigate regional differences and validate any action with real business data.

## 9. Limitations
This is descriptive analysis of simulated records. It does not establish causation, forecast future results, or represent Syntecxhub's real operations. Discount relationships should not be interpreted as proof that discounts caused a change in profit.

## 10. Deliverables
- `Dataset/Retail_Sales_Raw.csv`
- `Dataset/Retail_Sales_Cleaned.csv`
- `Dashboard/Interactive_Dashboard.html`
- `Screenshots/Executive_Overview.png`
- `Documentation/Business_Insights.md`
- `Documentation/Data_Dictionary.md`
- `Documentation/Data_Quality_Report.json`
- `PowerBI/DAX_Measures.dax`
- `PowerBI/Power_BI_Quick_Build_Guide.md`
- `SourceCode/Retail_Sales_Analysis.ipynb`

**Native Power BI note:** The HTML dashboard is not a `.pbix` file. The native Power BI report must be created and saved in Power BI Desktop following the included guide.
