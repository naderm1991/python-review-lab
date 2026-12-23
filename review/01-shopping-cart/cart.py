"""Shopping cart with coupon support.

All prices are integers in cents (e.g. 1999 = 19.99) to avoid float rounding.
"""


class Cart:
    def __init__(self, items=[]):
        # Each item is a dict: {"sku": str, "price": int, "qty": int}
        self.items = items

    def add(self, sku, price, qty=1):
        """Add an item. Adding the same SKU again increases its quantity."""
        for item in self.items:
            if item["sku"] == sku:
                item["qty"] += qty
                return
        self.items.append({"sku": sku, "price": price, "qty": qty})

    def remove(self, sku):
        """Remove an item completely from the cart."""
        for i in range(len(self.items)):
            if self.items[i]["sku"] == sku:
                del self.items[i]

    def subtotal(self):
        """Total price in cents before any coupon."""
        return sum(item["price"] * item["qty"] for item in self.items)

    def apply_coupon(self, coupon):
        """Return the total in cents after the coupon.

        coupon = {"type": "percent" | "fixed", "value": int, "min_subtotal": int}
        - percent: value is a percentage, e.g. 10 means 10% off
        - fixed:   value is an amount in cents
        The coupon only applies when subtotal >= min_subtotal.
        """
        subtotal = self.subtotal()
        if subtotal < coupon.get("min_subtotal", 0):
            return subtotal
        if coupon["type"] == "percent":
            discount = subtotal * coupon["value"] / 100
        else:
            discount = coupon["value"]
        return subtotal - discount
