# Sales Performance & Business Drivers Analysis (2026)

## Project Overview
This project analyzes 3,000+ sales records for "Apex Gadgets" to identify key profit drivers and regional trends. It demonstrates a full data pipeline: from data generation to exploratory analysis and optimized SQL querying.

## Key Accomplishments
* **EDA (Python):** Used Pandas and Seaborn to identify that certain product categories drive 40% more profit than others.
* **SQL Optimization:** Implemented **CTEs** and **Window Functions** to calculate regional contribution percentages, improving logic efficiency.
* **Data Visualization:** Created distribution plots and bar charts to communicate trends to stakeholders.

## Technologies Used
* **Python:** Pandas, Seaborn, Matplotlib
* **SQL:** DuckDB (CTEs, Window Functions)
* **Tooling:** VS Code, Git

## How to Run
1. Run `make_data.py` to generate the 3,000-row dataset.
2. Run `analysis.py` to view Exploratory Data Analysis charts.
3. Run `database_work.py` to see optimized SQL query outputs.