# Superstore Data Analysis & SQL Pipeline

This project is a data analysis script that processes raw e-commerce data from the Superstore dataset. It extracts and cleans the data using Python (Pandas), loads it into a local SQLite database, and runs a series of SQL queries to calculate business metrics. 

## Tech Stack
- Python (Pandas, Matplotlib)
- SQLite
- SQL

## Pipeline Overview

### 1. Data Cleaning & Preprocessing (Pandas)
- Loads the `Sample-Superstore.csv` file, handling `latin-1` encoding.
- Standardizes column names by converting them to lowercase and replacing spaces with underscores.
- Calculates `profit_margin` and categorizes it into 'Ujemna' (Negative), 'Niska' (Low), and 'Wysoka' (High).
- Filters the dataset to include only transactions with no discount (`discount == 0.0`) to analyze baseline sales.
- Casts date columns to standard datetime formats.

### 2. Database Integration
- Establishes a connection to a local SQLite database (`exam_superstore.db`).
- Dumps the cleaned DataFrame into a new SQL table called `clean_transactions`.

### 3. SQL Analytics
The script executes five specific queries to extract insights, relying heavily on SQL functions:
- **Running Total:** Calculates cumulative sales for the 'Technology' category using `SUM() OVER(PARTITION BY... ORDER BY)`.
- **Ranking Optimization:** Identifies the 2nd worst-performing product by profit in each customer segment using `DENSE_RANK()`.
- **Transaction Categorization:** Uses `CASE WHEN` to group order sizes into 'Male' (<50), 'Srednie' (50-200), and 'Duze' (>200) buckets, aggregating the count per region.
- **Month-over-Month (MoM) Dynamics:** Computes the month-to-month sales difference for 'Furniture' using the `LAG()` window function.
- **Matrix Transformation / Pivoting:** Converts row-based category data into separate columns per region using conditional aggregation (`SUM(CASE WHEN...)`).

### 4. Visualization
- Uses Matplotlib to plot a bar chart based on the SQL output, displaying the critical/worst products across different segments.

## How to run
1. Ensure you have `pandas` and `matplotlib` installed in your environment.
2. Place the `Sample-Superstore.csv` file in the same directory as the script.
3. Run the script. The SQLite database will be generated automatically, and the final plot will be displayed.