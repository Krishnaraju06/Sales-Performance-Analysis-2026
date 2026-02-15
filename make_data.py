import pandas as pd
import numpy as np
import random

# 1. Setup - We want 3,000 rows
n_rows = 3000

# 2. Create the "Ingredients"
products = ['Headphones', 'Smartwatch', 'Charger', 'Laptop', 'Tablet']
regions = ['North', 'South', 'East', 'West']

# 3. Generate Random Data
data = {
    'Date': pd.date_range(start='2026-01-01', periods=n_rows, freq='H'),
    'Product': [random.choice(products) for _ in range(n_rows)],
    'Region': [random.choice(regions) for _ in range(n_rows)],
    'Units_Sold': np.random.randint(1, 10, size=n_rows),
    'Unit_Price': np.random.choice([20, 50, 100, 500, 1000], size=n_rows),
}

# 4. Turn it into a Table (DataFrame)
df = pd.DataFrame(data)

# 5. Add a "Profit" column (Price * Units * a random margin)
df['Total_Revenue'] = df['Units_Sold'] * df['Unit_Price']
df['Profit'] = df['Total_Revenue'] * np.random.uniform(0.1, 0.3, size=n_rows)

# 6. Save it to a file!
df.to_csv('sales_data.csv', index=False)
print("Success! Your 'sales_data.csv' file has been created.")