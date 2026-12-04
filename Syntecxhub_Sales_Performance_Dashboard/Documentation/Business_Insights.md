# Business Insights — Retail Sales Performance Dashboard

> **Dataset note:** This is a synthetic demonstration dataset generated for this project. It is not company data and does not represent actual Syntecxhub sales. Currency is USD.

## Dataset and data quality
- Raw rows: 8,672
- Exact duplicate rows removed: 4
- Clean rows: 8,668
- Distinct orders: 5,200
- Distinct customers: 847
- Date coverage: 2014-01-01 to 2017-12-31
- Missing values after cleaning: 0
- Missing shipping modes were replaced with the most common mode; missing postal codes were filled using the state-level most common code.

## KPI summary
- Total sales: $4,907,003.25
- Total profit: $487,927.34
- Profit margin: 9.9%
- Total orders: 5,200
- Units sold: 34,393

## Findings from this dataset
1. **Sales leadership:** West is the highest-sales region, contributing $1,450,284.36.
2. **Profit leadership:** West contributes the highest total profit ($148,556.94).
3. **Category performance:** Technology leads revenue ($2,589,805.86); Technology leads total profit ($339,947.83).
4. **Product performance:** High-Speed Copier is the top product by sales ($442,667.02).
5. **Watchlist:** Tables has the lowest aggregate sub-category profit ($2,332.77).
6. **Discount impact:** Use the Discount Band chart to compare aggregate profit across discount bands. The chart is descriptive; it does not prove that discount alone causes lower profit.

## Recommendations
- Review products and sub-categories with negative total profit before increasing their promotional spend.
- Compare sales and profit together; revenue alone can make low-margin products appear successful.
- Monitor discount bands and require margin checks before approving large discounts.
- Investigate regional differences in both sales and profit, then test targeted inventory or marketing actions.

## Limitations
- All records are simulated for demonstration. Findings are valid only for this generated dataset.
- This is descriptive analysis, not a causal study or a forecast.
- Values are in USD and the geography is modeled on US regions.
