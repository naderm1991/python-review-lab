import unittest

from cart import Cart


class CartTest(unittest.TestCase):
    def test_add_and_subtotal(self):
        cart = Cart()
        cart.add("A", 1000, 2)
        cart.add("B", 500)
        self.assertEqual(cart.subtotal(), 2500)

    def test_same_sku_merges(self):
        cart = Cart([])
        cart.add("A", 1000)
        cart.add("A", 1000)
        self.assertEqual(len(cart.items), 1)
        self.assertEqual(cart.items[0]["qty"], 2)

    def test_remove_last_item(self):
        cart = Cart([])
        cart.add("A", 1000)
        cart.remove("A")
        self.assertEqual(cart.subtotal(), 0)

    def test_percent_coupon(self):
        cart = Cart([])
        cart.add("A", 10000)
        total = cart.apply_coupon({"type": "percent", "value": 10})
        self.assertEqual(total, 9000)

    def test_min_subtotal_not_reached(self):
        cart = Cart([])
        cart.add("A", 1000)
        total = cart.apply_coupon({"type": "fixed", "value": 500, "min_subtotal": 5000})
        self.assertEqual(total, 1000)


if __name__ == "__main__":
    unittest.main()
