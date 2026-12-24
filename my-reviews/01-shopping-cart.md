# My review 01: shopping cart

**Date:** 25 Dec 2026 · **Started:** __:__ · **Finished:** __:__ · **Rules:** 40 minutes, no AI, prove every bug by running it.
**Code:** [`review/01-shopping-cart/cart.py`](../review/01-shopping-cart/cart.py) · **Task:** [TASK.md](../review/01-shopping-cart/TASK.md) · **Checklist:** [CHECKLIST.md](../CHECKLIST.md)

```bash
cd ~/Projects/python-review-lab/review/01-shopping-cart
python3.12 -m unittest -v        # the teammate says all tests pass
python3.12                       # then try your own inputs here
```

---

## The spec (read this first)

This is everything the code is supposed to do, copied from `TASK.md` and the docstrings in `cart.py`. Judge the code only against these rules, and don't add requirements of your own.

**Task:** a teammate opened a PR with `cart.py` and says "All tests pass, ready to merge."

**Whole file:** "All prices are integers in cents (e.g. 1999 = 19.99) to avoid float rounding."

| Method | Signature | What it must do (docstring) |
|---|---|---|
| `__init__` | `__init__(self, items=[])` | Creates the cart. Each item is a dict `{"sku": str, "price": int, "qty": int}` |
| `add` | `add(self, sku, price, qty=1)` | "Add an item. Adding the same SKU again increases its quantity." |
| `remove` | `remove(self, sku)` | "Remove an item completely from the cart." |
| `subtotal` | `subtotal(self)` | "Total price in cents before any coupon." |
| `apply_coupon` | `apply_coupon(self, coupon)` | "Return the total in cents after the coupon." The coupon looks like `{"type": "percent" or "fixed", "value": int, "min_subtotal": int}`. For `percent`, the value is a percentage, so 10 means 10% off. For `fixed`, the value is an amount in cents. The coupon only applies when subtotal >= min_subtotal |

**In plain words (the same rules, without code):**

- A shopper has a cart. A new cart starts empty, unless it's created with some items already in it.
- The shopper can put a product in the cart, with its price and how many they want (1 if they don't say). If the same product is put in again, the cart keeps one line for it and only the quantity goes up.
- The shopper can take a product out of the cart. Taking it out removes the whole line, whatever the quantity.
- The cart can show the total before any discount, which is each product's price times its quantity, all added up.
- The shopper can use a coupon. A percentage coupon takes that percentage off, and a fixed coupon takes a fixed amount off. A coupon only works when the cart total is at least the coupon's minimum. The final amount is returned.
- All money is stored as whole cents, never as decimals, so 19.99 is stored as 1999.

**Existing tests:** `test_add_and_subtotal`, `test_same_sku_merges`, `test_remove_last_item`, `test_percent_coupon`, `test_min_subtotal_not_reached`.

---

## Pass 1: spec (5 min)

What should each function do? Write it in one sentence each, from the names, docstrings and TASK.md.

- add: add item correctly to the cart and update the cart total and subtotal and return missing if not found the products data
- removed: remove item
- subtotal: return the subtotal fo the cart 
- apply_coupon: apply coupon discount


## Pass 2: line by line (15 min)

Go through every line and ask the 10 trap questions. Note anything suspicious here, even if you're not sure yet.

| Line | What looks wrong | Trap # |
|---|---|---|
| | | |
| | | |
| | | |

## Pass 3: run it (15 min)

Prove each suspicion in `python3.12`. Paste the exact code you ran and its output.

```python

```

---

## Final review (5 min)

```
Verdict: Request changes / Approve (number of blocking bugs)

Blocking:
1. Line <n>: <what is wrong>.
   Proof: <input> → returns <actual>, expected <expected>.
   Fix: <smallest correct change>.

2. Line <n>:
   Proof:
   Fix:

Non-blocking:
- Line <n>:

Missing tests:
-
```

---

## Marking (filled in by Claude after I finish)

| Bug | Found? | Proof correct? | Fix correct? |
|---|---|---|---|
| | | | |

**Score:** /10 · **Missed bugs go to the missed-bug list in the Python plan.**
