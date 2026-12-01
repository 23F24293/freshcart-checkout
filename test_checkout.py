import unittest
from decimal import Decimal
from checkout import checkout


class TestCheckout(unittest.TestCase):
    def test_p1_empty_cart(self):
        result = checkout([], {}, "GOLD")
        self.assertEqual(result["status"], "REJECTED")
        self.assertEqual(result["reason"], "EMPTY_CART")

    def test_p2_out_of_stock(self):
        cart = [{"id": "DATE-500", "price": "2.500", "qty": 6}]
        result = checkout(cart, {"DATE-500": 5}, "GOLD")
        self.assertEqual(result["status"], "REJECTED")
        self.assertEqual(result["reason"], "OUT_OF_STOCK")

    def test_p3_gold_free_delivery(self):
        cart = [{"id": "RICE-5KG", "price": "3.500", "qty": 8}]
        result = checkout(cart, {"RICE-5KG": 20}, "GOLD")
        self.assertEqual(result["status"], "APPROVED")
        self.assertEqual(result["subtotal"], Decimal("28.000"))
        self.assertEqual(result["discount"], Decimal("2.800"))
        self.assertEqual(result["vat"], Decimal("1.260"))
        self.assertEqual(result["delivery"], Decimal("0.000"))
        self.assertEqual(result["total"], Decimal("26.460"))

    def test_p4_silver_free_delivery(self):
        cart = [{"id": "RICE-5KG", "price": "3.500", "qty": 8}]
        result = checkout(cart, {"RICE-5KG": 20}, "SILVER")
        self.assertEqual(result["status"], "APPROVED")
        self.assertEqual(result["subtotal"], Decimal("28.000"))
        self.assertEqual(result["discount"], Decimal("1.400"))
        self.assertEqual(result["vat"], Decimal("1.330"))
        self.assertEqual(result["delivery"], Decimal("0.000"))
        self.assertEqual(result["total"], Decimal("27.930"))

    def test_p5_standard_free_delivery(self):
        cart = [{"id": "RICE-5KG", "price": "3.500", "qty": 8}]
        result = checkout(cart, {"RICE-5KG": 20}, "STANDARD")
        self.assertEqual(result["status"], "APPROVED")
        self.assertEqual(result["subtotal"], Decimal("28.000"))
        self.assertEqual(result["discount"], Decimal("0.000"))
        self.assertEqual(result["vat"], Decimal("1.400"))
        self.assertEqual(result["delivery"], Decimal("0.000"))
        self.assertEqual(result["total"], Decimal("29.400"))

    def test_p6_standard_delivery_charged(self):
        cart = [{"id": "MILK-001", "price": "0.900", "qty": 5}]
        result = checkout(cart, {"MILK-001": 20}, "STANDARD")
        self.assertEqual(result["status"], "APPROVED")
        self.assertEqual(result["subtotal"], Decimal("4.500"))
        self.assertEqual(result["discount"], Decimal("0.000"))
        self.assertEqual(result["delivery"], Decimal("1.500"))
        self.assertEqual(result["vat"], Decimal("0.225"))
        self.assertEqual(result["total"], Decimal("6.225"))

    def test_p7_gold_two_items(self):
        cart = [
            {"id": "MILK-001", "price": "0.900", "qty": 10},
            {"id": "RICE-5KG", "price": "3.500", "qty": 4},
        ]
        result = checkout(cart, {"MILK-001": 20, "RICE-5KG": 20}, "GOLD")
        self.assertEqual(result["status"], "APPROVED")
        self.assertEqual(result["subtotal"], Decimal("23.000"))
        self.assertEqual(result["discount"], Decimal("2.300"))
        self.assertEqual(result["vat"], Decimal("1.035"))
        self.assertEqual(result["delivery"], Decimal("0.000"))
        self.assertEqual(result["total"], Decimal("21.735"))


if __name__ == "__main__":
    unittest.main()
