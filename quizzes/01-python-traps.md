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

#1
**What goes wrong (input, actual result, expected result):**

When different calls don't pass a list, the second call also has the tags from the first call, because the default list is created once and shared.

Example input:

```python
results = add_tag("#test1")
add_tag("#test1_0", results)
print(results)
results2 = add_tag("#test2")
print(results2)
```

Expected `results2`:

```python
["#test2"]
```

Actual `results2` (checked by running the buggy code):

```python
["#test1", "#test1_0", "#test2"]
```

**Fixed code:**

```python
def add_tag(tag, tags=None):
    if tags is None:
        tags = []
    tags.append(tag)
    return tags
```

Test of the fix:

```python
results = add_tag("#test1")
add_tag("#test1_0", results)
print(results)    # ['#test1', '#test1_0']
results2 = add_tag("#test2")
print(results2)   # ['#test2']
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
| 1 | ✅ #1 | ✅ | Good input, expected and actual structure. One detail was off: the actual `results2` is `['#test1', '#test1_0', '#test2']`, because `results` is the shared default list too. Run the buggy code before writing "actual" |
| 2 | | | |
| 3 | | | |
| 4 | | | |
| 5 | | | |

**Score:** /5
