"""Reusable functions for the e-commerce sales analysis project."""

from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd


REQUIRED_COLUMNS = {
    "order_id", "order_date", "customer_id", "product", "category",
    "quantity", "unit_price", "region", "payment_method",
}


def load_data(file_path):
    """Read a CSV file and check that the expected columns exist."""
    data = pd.read_csv(file_path)
    missing_columns = REQUIRED_COLUMNS.difference(data.columns)
    if missing_columns:
        raise ValueError(
            "Dataset is missing required columns: "
            + ", ".join(sorted(missing_columns))
        )
    return data


def clean_data(data):
    """Clean records and add calculated order revenue."""
    cleaned = data.copy()
    cleaned.columns = cleaned.columns.str.strip().str.lower()
    missing_columns = REQUIRED_COLUMNS.difference(cleaned.columns)
    if missing_columns:
        raise ValueError(
            "Dataset is missing required columns: "
            + ", ".join(sorted(missing_columns))
        )

    cleaned["order_date"] = pd.to_datetime(cleaned["order_date"], errors="coerce")
    cleaned["quantity"] = pd.to_numeric(cleaned["quantity"], errors="coerce")
    cleaned["unit_price"] = pd.to_numeric(cleaned["unit_price"], errors="coerce")

    cleaned = cleaned.dropna(subset=[
        "order_id", "order_date", "customer_id", "product",
        "category", "quantity", "unit_price",
    ])
    cleaned = cleaned.drop_duplicates(subset=["order_id"])
    cleaned = cleaned[
        (cleaned["quantity"] > 0) & (cleaned["unit_price"] >= 0)
    ].copy()
    cleaned["revenue"] = cleaned["quantity"] * cleaned["unit_price"]
    return cleaned


def calculate_kpis(data):
    """Return the main business performance indicators."""
    return {
        "total_revenue": float(data["revenue"].sum()),
        "total_orders": int(data["order_id"].nunique()),
        "total_units_sold": int(data["quantity"].sum()),
        "unique_customers": int(data["customer_id"].nunique()),
        "average_order_value": (
            float(np.mean(data.groupby("order_id")["revenue"].sum()))
            if not data.empty else 0.0
        ),
    }


def revenue_by_category(data):
    """Return revenue totals by product category, highest first."""
    return (
        data.groupby("category", as_index=False)["revenue"]
        .sum()
        .sort_values("revenue", ascending=False)
    )


def top_products(data, limit=10):
    """Return products ranked by units sold."""
    return (
        data.groupby("product", as_index=False)
        .agg(units_sold=("quantity", "sum"), revenue=("revenue", "sum"))
        .sort_values(["units_sold", "revenue"], ascending=False)
        .head(limit)
    )


def monthly_sales(data):
    """Return monthly revenue in calendar order."""
    monthly = data.assign(month=data["order_date"].dt.to_period("M").astype(str))
    return (
        monthly.groupby("month", as_index=False)["revenue"]
        .sum()
        .sort_values("month")
    )


def top_customers(data, limit=10):
    """Return customers ranked by total spend."""
    return (
        data.groupby("customer_id", as_index=False)["revenue"]
        .sum()
        .sort_values("revenue", ascending=False)
        .head(limit)
    )


def revenue_by_region(data):
    """Return revenue totals by sales region."""
    return (
        data.groupby("region", as_index=False)["revenue"]
        .sum()
        .sort_values("revenue", ascending=False)
    )


def create_charts(data, output_dir):
    """Create and save charts used in the project report."""
    output_dir = Path(output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)

    category = revenue_by_category(data)
    plt.figure(figsize=(9, 5))
    plt.bar(category["category"], category["revenue"])
    plt.title("Revenue by Product Category")
    plt.xlabel("Category")
    plt.ylabel("Revenue")
    plt.xticks(rotation=20, ha="right")
    plt.tight_layout()
    plt.savefig(output_dir / "revenue_by_category.png", dpi=150)
    plt.close()

    monthly = monthly_sales(data)
    plt.figure(figsize=(9, 5))
    plt.plot(monthly["month"], monthly["revenue"], marker="o")
    plt.title("Monthly Revenue Trend")
    plt.xlabel("Month")
    plt.ylabel("Revenue")
    plt.xticks(rotation=30, ha="right")
    plt.grid(True, alpha=0.3)
    plt.tight_layout()
    plt.savefig(output_dir / "monthly_revenue.png", dpi=150)
    plt.close()

    products = top_products(data, limit=10).sort_values("units_sold")
    plt.figure(figsize=(9, 6))
    plt.barh(products["product"], products["units_sold"])
    plt.title("Top Products by Units Sold")
    plt.xlabel("Units sold")
    plt.ylabel("Product")
    plt.tight_layout()
    plt.savefig(output_dir / "top_products.png", dpi=150)
    plt.close()

    regions = revenue_by_region(data)
    plt.figure(figsize=(8, 5))
    plt.bar(regions["region"], regions["revenue"])
    plt.title("Revenue by Region")
    plt.xlabel("Region")
    plt.ylabel("Revenue")
    plt.tight_layout()
    plt.savefig(output_dir / "revenue_by_region.png", dpi=150)
    plt.close()


def save_analysis_tables(data, output_dir):
    """Export analysis tables as CSV files."""
    output_dir = Path(output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)
    revenue_by_category(data).to_csv(output_dir / "category_revenue.csv", index=False)
    top_products(data).to_csv(output_dir / "top_products.csv", index=False)
    monthly_sales(data).to_csv(output_dir / "monthly_sales.csv", index=False)
    top_customers(data).to_csv(output_dir / "top_customers.csv", index=False)
    revenue_by_region(data).to_csv(output_dir / "region_revenue.csv", index=False)


def print_report(data):
    """Print a readable summary and selected findings."""
    kpis = calculate_kpis(data)
    print("\n" + "=" * 52)
    print("             E-COMMERCE SALES REPORT")
    print("=" * 52)
    print(f"Total revenue       : Rs. {kpis['total_revenue']:,.2f}")
    print(f"Total orders        : {kpis['total_orders']:,}")
    print(f"Units sold          : {kpis['total_units_sold']:,}")
    print(f"Unique customers    : {kpis['unique_customers']:,}")
    print(f"Average order value : Rs. {kpis['average_order_value']:,.2f}")

    print("\nRevenue by category:")
    print(revenue_by_category(data).to_string(index=False, formatters={
        "revenue": lambda value: f"Rs. {value:,.2f}"
    }))

    print("\nTop products by units sold:")
    print(top_products(data).to_string(index=False))

    print("\nTop customers by spend:")
    print(top_customers(data).to_string(index=False, formatters={
        "revenue": lambda value: f"Rs. {value:,.2f}"
    }))

    if not data.empty:
        best_category = revenue_by_category(data).iloc[0]
        best_product = top_products(data, limit=1).iloc[0]
        print("\nKey insights:")
        print(
            f"- Highest-revenue category: {best_category['category']} "
            f"(Rs. {best_category['revenue']:,.2f})."
        )
        print(
            f"- Best-selling product by quantity: {best_product['product']} "
            f"({int(best_product['units_sold'])} units)."
        )
