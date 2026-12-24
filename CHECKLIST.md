# Python code review checklist

Use this for every review in this repo. It's the same method as the no-AI review plan.

## The 7 steps (write one short note for each)

1. **Goal:** say in one sentence what the code must do. If there's a docstring or prompt, that's the spec.
2. **Inputs and outputs:** types, ranges, return value, what happens on error.
3. **Run it in your head:** follow one normal input line by line and note each variable's value.
4. **Edge cases:** empty, 0, 1 item, negative, `None`, duplicates, very large, unicode, wrong type, blank lines.
5. **Correctness:** off-by-one, `>` vs `>=`, wrong sort order, changing the caller's data, missing `return`, `/` vs `//`.
6. **Quality:** naming, duplication, Big-O, resources (files and connections closed), security (SQL injection, `eval`, paths).
7. **Prove it:** run the code with your edge cases. A bug only counts once you've shown it.

## The 3-pass method (so no bug is skipped)

| Pass | Time (of 40 min) | What to do |
|---|---|---|
| 1. Spec | 5 min | Read the prompt, docstring and tests only. Write the expected behaviour and 5–8 edge-case inputs **before** reading the code |
| 2. Line by line | 15 min | Check every line against the **10 traps** below. Mark each suspicious line |
| 3. Run it | 15 min | Run every edge case and every suspicious line. Write input → actual → expected |
| Final check | 5 min | Go through the trap table once more and tick each row as checked or not relevant |

After finding 2 bugs, assume there are more. No proof, no bug.

## The 10 traps (check every line against these in pass 2)

| # | Trap | Question to ask |
|---|---|---|
| 1 | **Data** | Is something shared or changed by mistake? (mutable default, aliasing, changing the caller's input) |
| 2 | **Boundaries** | `<` vs `<=`, off-by-one, `range` end, empty input, a single item? |
| 3 | **Types** | `/` gives a float, `None` reaching arithmetic, str vs int, tuple vs list? |
| 4 | **Control flow** | Missing `return`, `break`/`continue` misplaced, exception swallowed? |
| 5 | **Loops** | Changing what you loop over, generator used twice, wrong loop variable? |
| 6 | **Spec** | Does it match **every sentence** of the prompt or docstring (order, format, errors)? |
| 7 | **Resources** | Files/connections closed? Whole file read into memory? |
| 8 | **Speed** | Hidden O(n²), like `x in list` inside a loop? |
| 9 | **Security** | `eval`, SQL f-strings, `shell=True`, unchecked paths? |
| 10 | **Tests** | What do the tests **not** cover? |

## Python traps to check every time

| Trap | Example | Fix |
|---|---|---|
| Mutable default argument (#1) | `def f(x=[])` shares one list across calls | `def f(x=None): x = [] if x is None else x` |
| Lists are shared, not copied (#1) | `b = a`, then `b.append(1)` changes `a` too | `b = list(a)` or `copy.deepcopy(a)` |
| Changing a list while looping over it (#5) | `del items[i]` inside `for i in range(len(items))` skips the next item, then `IndexError`. `items.remove(x)` inside `for x in items` **silently skips** the next item. Test with **two matches next to each other** | **Delete one unique item** (id, SKU): `del` + `break`, and say why it's unique. **Delete several items:** `[x for x in items if x not in to_remove]`. **Same list object needed:** `items[:] = [...]` or loop backwards |
| Changing a dict or set while looping over it (#5) | `del d[k]` inside `for k in d` → `RuntimeError: dictionary changed size during iteration` | `for k in list(d):` or `{k: v for k, v in d.items() if ...}` |
| Wrong name in a comprehension (#5) | `[x for u in users if ...]` → `NameError`, or if `x` exists, the same `x` repeated (`[[], []]`, both one object) | The value before `for` must use the loop name: `[u for u in users if ...]` |
| `/` always returns a float (#3) | `7 / 2 == 3.5`, `10 / 5 == 2.0`, `1999 * 10 / 100 == 199.9` (cents become a float) | `//` for whole numbers (rounds **down**; `-7 // 2 == -4`). Money: int cents + a stated rounding rule, e.g. half up `(amount * pct + 50) // 100`, or `Decimal(...).quantize(..., ROUND_HALF_UP)` |
| `round()` rounds halves to **even** (#3) | `round(2.5) == 2`, `round(2.675, 2) == 2.67` (float can't store 2.675 exactly) | Check which rounding the spec wants. Use `Decimal` + `ROUND_HALF_UP` for money; never store money as float |
| `strip()` takes a **set of characters** (#3, #6) | `"mass".strip("ms") == "a"` | `removesuffix("ms")` (3.9+) |
| A line read from a file keeps its `\n` (#2) | `"\n"` is truthy, so `if not line` misses blank lines | `if not line.strip()` |
| File not closed (#7) | `f = open(p)` with no `close()` | `with open(p) as f:` |
| Late binding in lambdas (#5) | `[lambda: i for i in range(3)]` all return 2 | `lambda i=i: i` |
| `is` vs `==` (#3) | `==` compares **values**; `is` checks for **the same object**. `int("1000") is 1000` → False, while `==` → True (Python even warns: *"is" with a literal*). Works by luck for small ints −5..256, so small tests pass | `is` / `is not` for `None`, and for "is it the very same object?" checks (aliasing, enum members, sentinels). `==` for numbers, strings, lists, dicts. For booleans write `if flag:`, not `== True` or `is True` (PEP 8) |
| `x == None` instead of `x is None` (#3) | A class can redefine `==`: numpy `arr == None` returns an array, and `if arr == None:` raises `ValueError` | Write `if x is None:`. `is` can't be changed by any class, so it always returns a plain True/False. It's also the official Python style guide's rule (PEP 8) |
| No type conversion in `==` (#3) | `"5" == 5` is False, because Python never converts strings to numbers (PHP does). Values from JSON, CSV or forms often arrive as strings, so the comparison silently fails. Numbers are different: `1 == 1.0` and `True == 1` are both True. For example, the dict `{1: "a", True: "b"}` ends up with only one key, `{1: "b"}` | Convert first: `int(value) == 5` |
| `if not x:` treats 0 and empty values as "missing" (#3) | `if not x:` is True for every falsy value, not only `None`. The falsy values are `False`, `None`, `0`, `0.0`, `""`, `[]`, `{}`, `set()` and `()`. So when 0 is a valid value, for example a 0% discount, `if not pct:` wrongly treats it as "not given". Also note that `"0"`, `" "`, `"\n"` and `[0]` are truthy (PHP treats `"0"` as falsy) | Use `if pct is None:` when only `None` should mean "not given" |
| Catching everything (#4) | A bare `except` or an `except Exception` with only `pass` hides bugs, because it also catches errors you didn't expect, such as a typo (`NameError`) or a wrong type (`TypeError`). A bare `except` even catches Ctrl+C and `sys.exit()` | Catch only the error you expect, for example `except ValueError`, and keep the `try` block small. At the top level of a server or job, log the error with `logging.exception(...)` and then `raise` it again |

## Truthiness table: what `if` sees

`if x:` doesn't return anything. It runs its block when `bool(x)` is True, so `if x:` behaves exactly like `if bool(x):`. In the same way, `if not x:` behaves exactly like `if not bool(x):`. Only `x is None` checks for `None` alone.

| `x` (the value) | `bool(x)` | `if x:` / `if bool(x):` runs? | `not x` / `not bool(x)` | `if not x:` runs? | `x is None` |
|---|---|---|---|---|---|
| `0` | False | False | True | True | False |
| `0.0` | False | False | True | True | False |
| `5` | True | True | False | False | False |
| `None` | False | False | True | True | **True** |
| `False` | False | False | True | True | False |
| `True` | True | True | False | False | False |
| `""` (empty string) | False | False | True | True | False |
| `"hello"` | True | True | False | False | False |
| `"0"` (a string, not a number) | True | True | False | False | False |
| `" "` (a space) | True | True | False | False | False |
| `"\n"` (a newline) | True | True | False | False | False |
| `[]` (empty list) | False | False | True | True | False |
| `[0]` (a list with one item) | True | True | False | False | False |
| `{}` (empty dict) | False | False | True | True | False |

How to use it in a review. When you see `if not x:`, look at the column "`if not x:` runs?" (True means the block runs) and ask whether any of those values could be valid data. If 0 or `""` is a real value in that place, the code is wrong, and `if x is None:` is the fix. You can check any value yourself by typing `bool(value)` in `python3`.

## Review answer template

```
Verdict: Request changes (2 blocking bugs) / Approve / A is better than B.

Blocking:
1. Line <n>: <what is wrong>.
   Proof: <input> → returns <actual>, expected <expected>.
   Fix: <smallest correct change>.

Non-blocking:
- Line <n>: <naming / readability / missing test>.

Missing tests: <cases the tests should cover>.
```

A good review is **specific** (line, input, actual vs expected), **proved** (you ran it) and **short**.


new_list = []                    # ⑤ the brackets: start a new empty list
for u in users:                  # ① ② loop over the current users
if u not in inactive:        # ③ the filter
new_list.append(u)       # ④ what to keep
users = new_list                 # ⑤ point the name at the new list
