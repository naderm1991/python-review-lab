# Python review lab

Practice for **reading and reviewing Python code without AI**: finding real bugs, proving them by running the code, and writing clear review comments. I also build small Python projects here and review their pull requests on GitHub.

> The code under `review/` has **bugs on purpose**. It's practice material, not production code.

## Rules

1. **No AI while attempting.** Write the full review first. Only then ask for marking.
2. **Prove every bug** by running the code. A bug you can't show doesn't go in the review.
3. **Time every exercise** and log it in the table below.
4. Reviews go in `my-reviews/`, written in short, specific English.

## Part 1: review exercises

| # | Exercise | What it trains | Time limit |
|---|---|---|---|
| 01 | [Shopping cart with coupons](review/01-shopping-cart/TASK.md) | Tests that pass but miss bugs, mutable defaults, money maths | 30 min |
| 02 | [Access-log summary](review/02-log-summary/TASK.md) | Reviewing against a spec, real-world input, off-by-one | 40 min |
| 03 | [A/B: merge intervals](review/03-ab-merge-intervals/PROMPT.md) | Comparing two answers, checking every instruction | 30 min |

Method and traps: [CHECKLIST.md](CHECKLIST.md).

## Part 2: build and review projects

| # | Project | Python practised |
|---|---|---|
| 01 | [Expense tracker CLI](projects/01-expense-cli/SPEC.md) | argparse, dataclasses, json, unittest |
| 02 | [CSV order report](projects/02-csv-order-report/SPEC.md) | csv, collections, typing, performance |
| 03 | [Notes REST API](projects/03-notes-api/SPEC.md) | FastAPI, Pydantic, SQLAlchemy, pytest, CI |

For each project:

1. **Build** it on a branch (`project/01-expense-cli`) and open a PR to `main`.
2. **Self-review** the PR on GitHub with the checklist. Leave at least 3 review comments on your own lines, fix them, then merge.
3. **Review someone else's PR:** a PR with hidden bugs is opened against your project. Review it in GitHub's "Files changed" tab, with no AI, and choose *Request changes* or *Approve*.

## Progress log

| Date | Item | Time (min) | Bugs found / total | Score /10 | Lesson |
|---|---|---|---|---|---|
| | | | | | |

## Running the code

Exercises use only the standard library (Python 3.9+). Project 03 needs Python 3.12 and a virtual environment (see its spec).
