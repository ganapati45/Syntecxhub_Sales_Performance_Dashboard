# Syntecxhub — Retail Sales Performance Dashboard

**Internship Domain:** Data Analysis  
**Project:** Sales Performance Dashboard  
**Dataset:** Synthetic Retail Sales Demonstration Data  
**Currency:** USD

## 1. Project Overview

The Retail Sales Performance Dashboard is a data analysis project developed to explore retail sales performance using Python, data analysis techniques, and interactive dashboards.

The project focuses on understanding sales, profit, customer activity, product performance, regional performance, and discount-related trends.

The project includes a browser-based interactive dashboard and a native Power BI dashboard.

## 2. Important Data Disclosure

The included dataset is synthetically generated for demonstration purposes.

It is **not actual Syntecxhub company data** and does not represent real customers, transactions, or company performance. The findings and KPIs must not be presented as actual Syntecxhub business results.

## 3. Project Objectives

- Analyze overall sales and profit performance.
- Identify the most profitable and least profitable products.
- Compare sales performance across regions and categories.
- Understand monthly sales trends.
- Examine the relationship between discount bands and profit.
- Present business insights using interactive dashboards.

## 4. Tools and Technologies

- Python
- Pandas
- Jupyter Notebook
- HTML
- CSS
- JavaScript
- Plotly.js
- Microsoft Power BI Desktop

## 5. Dataset Information

The project uses two datasets:

- `Retail_Sales_Raw.csv` — Original demonstration dataset.
- `Retail_Sales_Cleaned.csv` — Cleaned dataset used for analysis and dashboard development.

### Data Quality Summary

| Metric | Result |
|---|---:|
| Raw Rows | 8,672 |
| Exact Duplicate Rows Removed | 4 |
| Clean Rows | 8,668 |
| Missing Values After Cleaning | 0 |
| Date Coverage | 2014–2017 |

## 6. Main Business KPIs

| KPI | Result |
|---|---:|
| Total Sales | $4,907,003.25 |
| Total Profit | $487,927.34 |
| Profit Margin | 9.94% |
| Sales Growth Rate | 16.38%* |
| Unique Orders | 5,200 |
| Units Sold | 34,393 |
| Total Customers | 847 |

*Values are calculated from the synthetic demonstration dataset.*
*Sales Growth Rate is calculated dynamically in Power BI based on the selected year and filters. The displayed 16.38% is the value from the current report state, not a universal result.*

## 7. Dashboard Features

### Browser-Based Interactive Dashboard

The browser-based dashboard provides interactive visualizations and filters for exploring sales performance.

Features include:
- Sales and profit analysis.
- Monthly sales trends.
- Regional performance.
- Category-wise performance.
- Product performance.
- Interactive filters for Year, Region, Category, and Segment.

Open `Dashboard/Interactive_Dashboard.html` using Chrome or Microsoft Edge. Internet access is required to load Plotly.js from its CDN.

### Power BI Dashboard

The project also includes a native Power BI report created using Power BI Desktop.

Dashboard features include:

- Seven KPI cards: Total Sales, Total Profit, Profit Margin, Sales Growth Rate, Total Orders, Total Quantity, and Total Customers.
- Monthly Sales Trend.
- Sales by Region.
- Sales and Profit by Category.
- Profit by Sub-Category.
- Top 10 Products by Sales.
- Top 10 Products by Profit.
- Bottom 10 Products by Profit.
- Discount Band vs Profit.

Interactive slicers:
- Year
- Region
- Category
- Discount Band

### Power BI File

The completed native Power BI report is available at:

`PowerBI/Sales_Performance_Dashboard.pbix`

Open this file using Microsoft Power BI Desktop.

## 8. Quick Start

### To view the browser dashboard

1. Open `Dashboard/Interactive_Dashboard.html` in Chrome or Microsoft Edge.
2. Use the available filters to explore the visualizations.

### To view the Power BI dashboard

1. Install and open Microsoft Power BI Desktop.
2. Open `PowerBI/Sales_Performance_Dashboard.pbix`.
3. Explore the KPI cards, charts, and interactive slicers.

### Supporting files

- `PowerBI/DAX_Measures.dax` — DAX measures used in the report.
- `PowerBI/Power_BI_Quick_Build_Guide.md` — Power BI build instructions.
- `Documentation/Project_Report.pdf` — Project report.
- `Documentation/Business_Insights.md` — Business insights and limitations.

## 9. Project Folder Structure

```text
Syntecxhub_Sales_Performance_Dashboard/
│
├── Dashboard/
│   └── Interactive_Dashboard.html
│
├── Dataset/
│   ├── Retail_Sales_Raw.csv
│   └── Retail_Sales_Cleaned.csv
│
├── Documentation/
│   ├── Project_Report.pdf
│   ├── Project_Report.md
│   ├── Business_Insights.md
│   ├── Data_Dictionary.md
│   ├── Data_Quality_Report.json
│   └── Submission_Checklist.md
│
├── PowerBI/
│   ├── Sales_Performance_Dashboard.pbix
│   ├── DAX_Measures.dax
│   └── Power_BI_Quick_Build_Guide.md
│
├── Screenshots/
│   ├── Executive_Overview.png
│   └── Final_Sales_Performance_Dashboard.png
│
├── SourceCode/
│   ├── analyze_sales.py
│   └── Retail_Sales_Analysis.ipynb
│
└── README.md
```

## 10. GitHub Repository

Project repository:

https://github.com/ganapati45/Syntecxhub_Sales_Performance_Dashboard

The repository contains the datasets, dashboard files, documentation, screenshots, source code, and the completed Power BI report.

## 11. Limitations

- The dataset is synthetic and does not represent real company transactions.
- Business insights are based only on the supplied demonstration data.
- The browser dashboard requires internet access to load Plotly.js from its CDN.
- Dashboard results should be interpreted as demonstration findings, not actual business performance.

## 12. Sharing and Intellectual Property

Before making this repository public, confirm with the Syntecxhub administrator whether public sharing is permitted and whether the project files may be shared.

Do not upload offer letters, personal documents, passwords, API keys, or other confidential information.

---

**Project:** Retail Sales Performance Dashboard  
**Internship Domain:** Data Analysis  
**Deliverables:** Interactive HTML Dashboard, Power BI Dashboard, Dataset, Documentation, Screenshots, and Source Code