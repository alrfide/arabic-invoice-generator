"""Run: python3 tests/test_invoice.py"""
import sys
import unittest
from decimal import Decimal
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent / "src"))
from invoice import compute, render_html, tafqeet  # noqa: E402

SAMPLE = {
    "company": "صيدلية النور", "company_info": "ذمار — خط المغرب",
    "number": "2026-001", "date": "2026-12-14", "customer": "أحمد محمد",
    "currency": "ريال", "discount": 500, "tax_rate": 0.05,
    "items": [
        {"name": "باراسيتامول 500mg", "qty": 10, "price": 300},
        {"name": "فيتامين C", "qty": 2, "price": 1200},
    ],
}


class TafqeetTests(unittest.TestCase):
    def test_units_and_teens(self):
        self.assertEqual(tafqeet(0), "صفر")
        self.assertEqual(tafqeet(7), "سبعة")
        self.assertEqual(tafqeet(15), "خمسة عشر")

    def test_tens_and_hundreds(self):
        self.assertEqual(tafqeet(42), "اثنان وأربعون")
        self.assertEqual(tafqeet(350), "ثلاثمائة وخمسون")

    def test_thousands_and_millions(self):
        self.assertEqual(tafqeet(1000), "ألف")
        self.assertEqual(tafqeet(2000), "ألفان")
        self.assertEqual(tafqeet(5000), "خمسة آلاف")
        self.assertEqual(tafqeet(1234), "ألف ومائتان وأربعة وثلاثون")
        self.assertEqual(tafqeet(1_000_000), "مليون")

    def test_negative_rejected(self):
        with self.assertRaises(ValueError):
            tafqeet(-5)


class ComputeTests(unittest.TestCase):
    def test_totals_with_discount_and_tax(self):
        _, subtotal, discount, tax, total = compute(
            SAMPLE["items"], discount=500, tax_rate=0.05)
        self.assertEqual(subtotal, Decimal("5400"))
        self.assertEqual(discount, Decimal("500"))
        self.assertEqual(tax, Decimal("245.00"))  # (5400-500)*5%
        self.assertEqual(total, Decimal("5145.00"))

    def test_decimal_rounding_half_up(self):
        _, _, _, tax, _ = compute(
            [{"name": "x", "qty": 1, "price": "10.005"}], tax_rate=0)
        self.assertEqual(tax, Decimal("0.00"))

    def test_invalid_discount(self):
        with self.assertRaises(ValueError):
            compute(SAMPLE["items"], discount=99999)


class RenderTests(unittest.TestCase):
    def test_rtl_html_with_words_and_totals(self):
        page = render_html(SAMPLE)
        self.assertIn('dir="rtl"', page)
        self.assertIn("5,145.00", page)
        self.assertIn("خمسة آلاف ومائة وخمسة وأربعون", page)
        self.assertIn("صيدلية النور", page)

    def test_html_escaping(self):
        evil = {**SAMPLE, "customer": "<script>alert(1)</script>"}
        page = render_html(evil)
        self.assertNotIn("<script>alert(1)</script>", page)
        self.assertIn("&lt;script&gt;", page)


if __name__ == "__main__":
    unittest.main(verbosity=2)
