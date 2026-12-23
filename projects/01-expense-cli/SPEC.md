# Project 01: expense tracker CLI

**Time:** 3–4 h · **Python:** standard library only · **You write all the code yourself.**

## What to build

A command-line app that stores expenses in a JSON file.

```bash
python3 expenses.py add 120.50 food "lunch with team"
python3 expenses.py add 900 rent
python3 expenses.py list                 # table: id, date, amount, category, note
python3 expenses.py list --category food
python3 expenses.py total --month 2026-12
python3 expenses.py delete 3
```

## Requirements

- `argparse` with sub-commands.
- Store money in **piastres/cents as int**, never float. Print it with 2 decimals.
- Data in `expenses.json`. If the file doesn't exist, start empty. If it's broken JSON, print a clear error and exit with code 1.
- Reject bad input with a clear message: negative or zero amount, unknown id, bad month format.
- Split the code: `storage.py` (load/save), `expenses.py` (CLI), `models.py` (a `dataclass Expense`).
- Tests with `unittest` for: adding, total by month, deleting an unknown id, broken JSON file.

## Python you'll practise

`argparse`, `dataclasses`, `json`, `pathlib`, `datetime`, `with open(...)`, `unittest`, exit codes.
