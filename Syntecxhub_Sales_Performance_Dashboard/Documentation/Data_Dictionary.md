# Data Dictionary

> Synthetic demonstration dataset; values are illustrative and in USD.

| Column | Description | Data type |
|---|---|---|
| `Row ID` | Unique row identifier for a transaction line. | int64 |
| `Order ID` | Identifier for a customer order; may appear on multiple product lines. | object |
| `Order Date` | Date the order was placed. | object |
| `Ship Date` | Date the order was shipped. | object |
| `Ship Mode` | Shipping service level. | object |
| `Customer ID` | Synthetic customer identifier. | object |
| `Customer Name` | Synthetic customer name. | object |
| `Segment` | Customer segment. | object |
| `Country` | Country associated with the transaction. | object |
| `City` | City associated with the transaction. | object |
| `State` | State associated with the transaction. | object |
| `Postal Code` | Postal code associated with the transaction. | int64 |
| `Region` | Sales region. | object |
| `Product ID` | Synthetic product identifier. | object |
| `Category` | Top-level product category. | object |
| `Sub-Category` | Product sub-category. | object |
| `Product Name` | Product name. | object |
| `Sales` | Sales revenue for the transaction line, in USD. | float64 |
| `Quantity` | Number of units in the transaction line. | int64 |
| `Discount` | Discount rate applied to the transaction line. | float64 |
| `Profit` | Profit for the transaction line, in USD. | float64 |
| `Year` | Calendar year extracted from Order Date. | int64 |
| `Quarter` | Calendar quarter extracted from Order Date. | object |
| `Month Number` | Calendar month number extracted from Order Date. | int64 |
| `Month Name` | Abbreviated calendar month name. | object |
| `Year-Month` | Year and month label for time-series reporting. | object |
| `Profit Margin` | Profit divided by sales for the transaction line. | float64 |
| `Discount Band` | Grouped discount range for analysis. | object |
