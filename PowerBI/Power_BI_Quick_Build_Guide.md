# Power BI quick-build guide

The included `Dashboard/Interactive_Dashboard.html` is a working interactive preview. To satisfy a requirement for a native Power BI report, create and save a `.pbix` in Power BI Desktop using the steps below.

1. Open Power BI Desktop → Get data → Text/CSV → select `Dataset/Retail_Sales_Cleaned.csv`.
2. Load the file. Rename the imported table to `Orders` in the Fields pane if needed.
3. Open `PowerBI/DAX_Measures.dax`. Create each measure and calculated table/column in Power BI (the file contains line-by-line expressions).
4. Create the relationship `DateTable[Date]` (one) → `Orders[Order Date]` (many). Mark DateTable as the date table. Sort `DateTable[Month Name]` by `DateTable[Month Number]`.
5. Page 1 — Executive Overview: add Card visuals for Total Sales, Total Profit, Total Orders, Profit Margin; a Line chart (Year-Month, Total Sales); a clustered bar chart (Region, Total Sales); a column chart (Category, Total Sales); add slicers for Year, Region, Segment.
6. Page 2 — Product & Regional Analysis: add a bar chart (Sub-Category, Total Profit); a Top N 10 bar chart (Product Name by Total Sales); a table (Product Name, Total Sales, Total Profit); a scatter chart (Discount, Profit); add a Category slicer.
7. Format Sales and Profit as currency (USD), Profit Margin and YoY Growth as percentages. Use clear titles and consistent colors.
8. Save as `Dashboard/Sales_Performance_Dashboard.pbix`.

**Important:** the HTML preview is not a `.pbix` file. It is provided as a usable dashboard preview and validation artifact; the native Power BI file must be saved from Power BI Desktop.
