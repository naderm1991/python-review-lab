# Quiz 01: Python traps

**Date:** 24 Dec 2026 · **Rules:** no running the code and no AI. You may look at the "10 traps" table in the [checklist](../CHECKLIST.md) for the numbers, but not the "Python traps to check every time" examples, because they contain the answers.
For each snippet, write the trap number (1 to 10 from the checklist), what goes wrong with a concrete input, and the fixed code.

---

## 1.

```python
def add_tag(tag, tags=[]):
    tags.append(tag)
    return tags
```

**Trap number:**

**What goes wrong (input, actual result, expected result):**

**Fixed code:**

```python

```

---

## 2.

```python
def apply_discount(total, pct=None):
    if not pct:
        pct = 10
    return total - total * pct // 100
```

**Trap number:**

**What goes wrong (input, actual result, expected result):**

**Fixed code:**

```python

```

---

## 3.

```python
for i in range(len(orders)):
    if orders[i]["status"] == "cancelled":
        del orders[i]
```

**Trap number:**

**What goes wrong (input, actual result, expected result):**

**Fixed code:**

```python

```

---

## 4.

```python
try:
    qty = int(request_qty)
except:
    qty = 0
```

**Trap number:**

**What goes wrong (input, actual result, expected result):**

**Fixed code:**

```python

```

---

## 5.

```python
user_id = request.args.get("id")      # comes from the URL, for example "42"
if user_id == 42:
    show_profile()
```

**Trap number:**

**What goes wrong (input, actual result, expected result):**

**Fixed code:**

```python

```

---

## Result (filled in after marking)

| # | Trap correct? | Fix correct? | Note |
|---|---|---|---|
| 1 | | | |
| 2 | | | |
| 3 | | | |
| 4 | | | |
| 5 | | | |

**Score:** /5
