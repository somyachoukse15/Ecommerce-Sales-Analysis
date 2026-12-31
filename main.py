"""Run the complete e-commerce sales analysis."""

from pathlib import Path

from analysis import (
    clean_data,
    create_charts,
    load_data,
    print_report,
    save_analysis_tables,
)


BASE_DIR = Path(__file__).resolve().parent
DATA_FILE = BASE_DIR / "data" / "sales.csv"
REPORT_DIR = BASE_DIR / "reports"


def main():
    print("=" * 52)
    print("             E-COMMERCE SALES ANALYSIS")
    print("=" * 52)

    try:
        raw_data = load_data(DATA_FILE)
        print(f"\nDataset loaded: {len(raw_data)} rows")
        print(f"Columns: {', '.join(raw_data.columns)}")

        sales_data = clean_data(raw_data)
        removed_rows = len(raw_data) - len(sales_data)
        print(f"\nData cleaning complete. Rows removed: {removed_rows}")
        print(f"Valid records: {len(sales_data)}")

        if sales_data.empty:
            print("No valid sales records were found. Nothing to analyse.")
            return

        print_report(sales_data)
        save_analysis_tables(sales_data, REPORT_DIR)
        create_charts(sales_data, REPORT_DIR)

        print("\n" + "=" * 52)
        print("Analysis complete!")
        print(f"Reports and charts saved in: {REPORT_DIR}")
        print("=" * 52)

    except FileNotFoundError:
        print(f"Dataset file not found: {DATA_FILE}")
        print("Make sure data/sales.csv exists in the project folder.")
    except (ValueError, pd.errors.ParserError) as error:
        print(f"Could not process the dataset: {error}")


if __name__ == "__main__":
    import pandas as pd
    main()
