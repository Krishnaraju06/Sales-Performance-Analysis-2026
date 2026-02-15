import pandas as pd
import duckdb

# Load the data we made
df = pd.read_csv('sales_data.csv')

# --- This is the "Lead Analyst" SQL Query ---
# We are using a CTE (WITH...) and a Window Function (SUM OVER...)
sql_query = """
WITH MonthlySummary AS (
    SELECT 
        Product,
        Region,
        SUM(Total_Revenue) as Revenue
    FROM df
    GROUP BY Product, Region
)
SELECT 
    Product,
    Region,
    Revenue,
    -- Window Function: Calculate % of total revenue for that product
    SUM(Revenue) OVER(PARTITION BY Product) as TotalProductRevenue,
    (Revenue / SUM(Revenue) OVER(PARTITION BY Product)) * 100 as PercentageContribution
FROM MonthlySummary
ORDER BY Product, PercentageContribution DESC
"""

# Run the query
result = duckdb.query(sql_query).df()

print("--- SQL Optimized Results ---")
print(result.head(10))