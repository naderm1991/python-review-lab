# Project 02: CSV order report

**Time:** 3–4 h · **Python:** standard library only · **You write all the code yourself.**

## What to build

A script that reads an orders CSV and prints a sales report, close to the e-commerce work you did at Salla.

Input `orders.csv`:

```
order_id,date,customer,sku,qty,unit_price,coupon
1001,2026-12-01,ali@example.com,TSHIRT-M,2,15000,WINTER10
1002,2026-12-01,sara@example.com,MUG,1,4500,
```

Output:

- Total revenue after coupons, per day and for the whole file.
- Top 5 products by revenue.
- Number of orders per coupon, and the total discount each coupon gave.
- A list of **invalid rows** with the reason (missing field, qty ≤ 0, bad date), without stopping the whole report.

## Requirements

- `csv.DictReader`, a `dataclass Order`, type hints everywhere.
- Coupons come from `coupons.json`: `{"WINTER10": {"type": "percent", "value": 10}}`.
- Money as int (halalas/cents). Round discounts the same way every time and write the rule in the README.
- Works on a 100,000-row file in under 2 seconds (generate one with a small script).
- Tests with `unittest` for: a percent coupon, an unknown coupon, an invalid row, an empty file.

## Python you'll practise

`csv`, `collections.Counter` and `defaultdict`, `sorted(key=...)`, generators, `typing`, simple timing with `time.perf_counter`.
