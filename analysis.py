import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

# 1. Load the data we made
df = pd.read_csv('sales_data.csv')

# 2. Basic Inspection (This prints to your terminal)
print("--- Data Summary ---")
print(df.describe())

# 3. Visualization 1: Which product is the king of Profit?
plt.figure(figsize=(10, 6))
sns.barplot(data=df, x='Product', y='Profit', estimator=sum, palette='viridis')
plt.title('Total Profit by Product')
plt.ylabel('Total Profit ($)')
plt.show()

# 4. Visualization 2: Profit across different Regions
plt.figure(figsize=(10, 6))
sns.boxplot(data=df, x='Region', y='Profit', palette='Set2')
plt.title('Profit Distribution by Region')
plt.show()