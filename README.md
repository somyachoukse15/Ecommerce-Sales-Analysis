# E-commerce Sales Data Analysis

A complete beginner-friendly data analytics project built with Python, Pandas, NumPy and Matplotlib. It analyses a sample online-store dataset and produces business performance metrics, summary tables and charts.

> **Dataset notice:** `data/sales.csv` contains 60 synthetic sample orders created for learning. It is not real customer or company data.

## Project questions

- How much revenue did the store generate?
- How many orders and units were sold?
- What is the average order value?
- Which product category generated the most revenue?
- Which products sold the most units?
- How did revenue change month by month?
- Which customers spent the most?
- Which region generated the most revenue?

## Tools

- **Python** — project programming language
- **Pandas** — loading, cleaning, grouping and analysing tabular data
- **NumPy** — numerical computing dependency
- **Matplotlib** — charts and visualisation
- **unittest** — basic automated tests

## Repository structure

```text
Ecommerce-Sales-Analysis/
├── data/
│   └── sales.csv
├── reports/                  # Created when the program runs
│   ├── category_revenue.csv
│   ├── monthly_sales.csv
│   ├── top_customers.csv
│   ├── top_products.csv
│   ├── region_revenue.csv
│   └── *.png                  # Generated charts
├── tests/
│   └── test_analysis.py
├── analysis.py                # Cleaning, KPIs, analysis and charts
├── main.py                    # Main program
├── requirements.txt
├── .gitignore
└── README.md
```

## Setup and run (Windows)

1. Download this repository using **Code → Download ZIP**, then extract it.
2. Open the extracted project folder.
3. Click the File Explorer address bar, type `cmd`, and press Enter.
4. Install the dependencies:

   ```bash
   py -m pip install -r requirements.txt
   ```

5. Run the analysis:

   ```bash
   py main.py
   ```

The program prints a summary in Command Prompt and creates CSV analysis tables and PNG charts in the `reports/` folder.

## Run the tests

From the project folder, run:

```bash
py -m unittest discover -s tests -v
```

## Analysis and data-cleaning workflow

1. Load the CSV file and validate its required columns.
2. Convert dates and numeric columns to suitable data types.
3. Remove records with missing essential values.
4. Remove duplicate order IDs and invalid quantities/prices.
5. Calculate revenue as `quantity × unit_price`.
6. Group and compare sales by category, product, month, customer and region.
7. Export analysis tables and visualisations.

## Output charts

The program generates:

- Revenue by product category
- Monthly revenue trend
- Top products by units sold
- Revenue by region

## Limitations

- The dataset is small and synthetic; findings are for practice only.
- Each row represents one order line in this sample dataset. Order totals are calculated by summing line revenue per order.
- The results should not be interpreted as real market or business performance.

## Future improvements

- Add profit, discounts, shipping and returns.
- Analyse repeat-purchase behaviour and customer segments.
- Build an interactive dashboard.
- Use a larger public retail dataset and compare results.

## Author

**Somya Choukse**  
B.Tech CSE — Data Science
