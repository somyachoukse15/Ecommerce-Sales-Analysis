"""Basic automated tests for the sales analysis functions."""

import unittest

import pandas as pd

from analysis import calculate_kpis, clean_data, monthly_sales, top_products


class SalesAnalysisTests(unittest.TestCase):
    def setUp(self):
        self.raw = pd.DataFrame({
            "order_id": ["A1", "A2", "A3"],
            "order_date": ["2025-01-05", "2025-01-10", "2025-02-02"],
            "customer_id": ["C1", "C2", "C1"],
            "product": ["Mouse", "Keyboard", "Mouse"],
            "category": ["Electronics", "Electronics", "Electronics"],
            "quantity": [2, 1, 3],
            "unit_price": [500, 1000, 500],
            "region": ["North", "South", "North"],
            "payment_method": ["UPI", "Card", "UPI"],
        })

    def test_clean_data_calculates_revenue(self):
        cleaned = clean_data(self.raw)
        self.assertEqual(cleaned["revenue"].tolist(), [1000, 1000, 1500])

    def test_kpis(self):
        cleaned = clean_data(self.raw)
        kpis = calculate_kpis(cleaned)
        self.assertEqual(kpis["total_revenue"], 3500.0)
        self.assertEqual(kpis["total_orders"], 3)
        self.assertEqual(kpis["unique_customers"], 2)

    def test_top_products(self):
        result = top_products(clean_data(self.raw), limit=1)
        self.assertEqual(result.iloc[0]["product"], "Mouse")
        self.assertEqual(result.iloc[0]["units_sold"], 5)

    def test_monthly_sales(self):
        result = monthly_sales(clean_data(self.raw))
        self.assertEqual(result["month"].tolist(), ["2025-01", "2025-02"])


if __name__ == "__main__":
    unittest.main()
