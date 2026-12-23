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
| 2. Line by line | 15 min | Check every line against the 7 steps above and the traps below. Mark each suspicious line |
| 3. Run it | 15 min | Run every edge case and every suspicious line. Write input → actual → expected |
| Final check | 5 min | Go through the trap table once more and tick each row as checked or not relevant |

After finding 2 bugs, assume there are more. No proof, no bug.

## Python traps to check every time

| Trap | Example | Fix |
|---|---|---|
| Mutable default argument | `def f(x=[])` shares one list across calls | `def f(x=None): x = [] if x is None else x` |
| Lists are shared, not copied | `b = a`, then `b.append(1)` changes `a` too | `b = list(a)` or `copy.deepcopy(a)` |
| Changing a list while looping over it | `del items[i]` inside `for i in range(len(items))` | Build a new list, or `break` after deleting |
| `/` always returns a float | `7 / 2 == 3.5`, `10 / 5 == 2.0` | `//` for whole numbers, `round()` for money |
| `strip()` takes a **set of characters** | `"mass".strip("ms") == "a"` | `removesuffix("ms")` (3.9+) |
| A line read from a file keeps its `\n` | `"\n"` is truthy, so `if not line` misses blank lines | `if not line.strip()` |
| File not closed | `f = open(p)` with no `close()` | `with open(p) as f:` |
| Late binding in lambdas | `[lambda: i for i in range(3)]` all return 2 | `lambda i=i: i` |
| `is` vs `==` | `x is 1000` can be False | `is` only for `None`, `True`, `False` |
| Catching everything | `except:` or `except Exception: pass` hides bugs | Catch the specific error, log it |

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
