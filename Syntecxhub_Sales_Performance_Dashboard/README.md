# Syntecxhub — Retail Sales Performance Dashboard

**Internship domain:** Data Analysis  
**Project:** Sales Performance Dashboard  
**Dataset:** Synthetic retail sales demonstration data  
**Currency:** USD

## Important data disclosure
The included dataset is synthetically generated for demonstration. It is **not actual Syntecxhub company data**, does not represent real customers or transactions, and must not be presented as company results.

## Quick start
1. Open `Dashboard/Interactive_Dashboard.html` in Chrome or Microsoft Edge. Internet access is required to load Plotly.js from its CDN.
2. Use the Year, Region, Category, and Segment filters to explore the report.
3. Read `Documentation/Project_Report.pdf` or `Documentation/Project_Report.md` for the project overview.
4. Read `Documentation/Business_Insights.md` for findings and limitations.
5. To create a native Power BI report, follow `PowerBI/Power_BI_Quick_Build_Guide.md`, import `Dataset/Retail_Sales_Cleaned.csv`, use `PowerBI/DAX_Measures.dax`, and save a `.pbix` from Power BI Desktop.

## Folder structure
```text
Syntecxhub_Sales_Performance_Dashboard/
├── Dataset/
│   ├── Retail_Sales_Raw.csv
│   └── Retail_Sales_Cleaned.csv
├── Dashboard/
│   └── Interactive_Dashboard.html
├── Screenshots/
│   └── Executive_Overview.png
├── Documentation/
│   ├── Project_Report.pdf
│   ├── Project_Report.md
│   ├── Business_Insights.md
│   ├── Data_Dictionary.md
│   ├── Data_Quality_Report.json
│   └── Submission_Checklist.md
├── PowerBI/
│   ├── DAX_Measures.dax
│   └── Power_BI_Quick_Build_Guide.md
├── SourceCode/
│   ├── analyze_sales.py
│   └── Retail_Sales_Analysis.ipynb
└── README.md
```

## Data quality
- Raw rows: 8,672
- Exact duplicate rows removed: 4
- Clean rows: 8,668
- Missing values after cleaning: 0
- Date coverage: 2014-01-01 to 2017-12-31

## Main KPIs
| KPI | Result |
|---|---:|
| Total Sales | $4,907,003.25 |
| Total Profit | $487,927.34 |
| Profit Margin | 9.94% |
| Unique Orders | 5,200 |
| Units Sold | 34,393 |

## Tools
Python, pandas, Jupyter Notebook, HTML, CSS, JavaScript, Plotly.js, and Power BI (native report build guide included).

## Native Power BI status
The HTML file is a working browser-based interactive dashboard. It is **not a `.pbix` file**. Create and save the native Power BI report in Power BI Desktop before claiming that a Power BI `.pbix` deliverable is complete.

## GitHub and sharing
Before publishing this repository, confirm with the Syntecxhub admin whether it must be public or private and whether the project files may be shared. The offer letter includes an intellectual-property term. Do not upload the offer letter, personal documents, passwords, API keys, or private information.
