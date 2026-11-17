# Fundora — Personal Expense Tracker

## Overview

Fundora is a Flask project scaffold for recording personal income and expenses. The implementation in `app.py` and `models.py` has been replaced with assigned TODOs for the group to complete.

## Group / members

- **Group:** [Group_03]
- **Section:** [BSIT-WMT-4-2]
- **Members (alphabetical by surname):**
  1. BIANDILLA, ANGELITO P.
  2. LAFORTEZA, JOHN PAUL A.
  3. MANILING, MARY GRACE
  4. PARAL, MARC HENRY
  5. VALERIO, RAYMUND C.



## Planned features

- Add income or expenses with a description, amount, and category.
- View all transactions and calculate total income, total expenses, and remaining balance.
- Remove a transaction using its unique ID.
- Validate transaction type, required fields, and positive amounts with at most two decimal places.
- Display readable success and validation messages.

## Planned class and application flow

Once implemented, `ExpenseTracker` will store transaction objects, validate new entries, remove transactions by unique ID, and calculate totals using Python's `Decimal` type for currency. Flask will handle the GET request for the dashboard and POST requests for adding/removing records. The Jinja2 templates will render the totals and transaction list.

## Project structure

```text
Personal-Budget-Tracker/
├── app.py
├── models.py
├── requirements.txt
├── .gitignore
├── tests/
│   └── test_app.py
├── templates/
│   ├── base.html
│   └── index.html
└── static/
    └── style.css
```

## Setup and run (Windows)

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python app.py
```

Open <http://127.0.0.1:5000> in your browser. If the `py` launcher is unavailable, use `python -m venv .venv` instead.

The server scaffold may start, but the transaction routes and model methods are intentionally unfinished. Complete the TODOs in `app.py` and `models.py` before using the app.

## How to use

After completing the TODOs:

1. Select whether the entry is income or an expense.
2. Enter a description, a positive amount in pesos, and a category.
3. Select **Add transaction** to update the table and totals.
4. Select **Remove** beside an entry to delete it.

The remaining balance is total income minus total expenses. The app uses Flask routes for GET/POST requests and Jinja2 templates to display the transaction list and summaries.

## Test evidence

Automated tests use Python's built-in `unittest` framework and Flask's test client. The cases below are acceptance checks for the assigned work. They are expected to fail until the TODOs in `app.py` and `models.py` are implemented. Run them from the project directory:

```powershell
.\.venv\Scripts\python.exe -m unittest discover -s tests -v
```

| # | Test case | Input / action | Expected result |
|---|---|---|---|
| 1 | Calculate balance | Add income ₱1,000 and expense ₱250 | Income ₱1,000, expenses ₱250, balance ₱750 |
| 2 | Reject negative amount | Add an expense of -₱50 | Validation error; transaction is not saved |
| 3 | Reject zero amount | Add an expense of ₱0 | Validation error; transaction is not saved |
| 4 | Reject invalid amount | Submit nonnumeric text or an amount with more than two decimal places | Validation error; transaction is not saved |
| 5 | Require description and category | Submit a blank description or category | Validation error; transaction is not saved |
| 6 | Add and remove from the form | Add a valid transaction, then remove it | Entry appears after adding and disappears after removal; totals update |
| 7 | Reject invalid transaction type | Submit a type other than income or expense | Validation error; transaction is not saved |
| 8 | Preserve cents | Add an income of ₱1.25 | Balance is displayed and calculated as ₱1.25 |

After the tests pass, run the app and repeat cases 1, 2, 5, and 6 using the form. Capture screenshots of the dashboard, updated totals after a valid submission, and the validation message for an invalid amount as submission evidence.

## Known limitations

Transactions are stored in memory only. They are cleared when the application restarts, and there is no login or multi-user support. Flask debug mode is enabled for local development; do not expose this development server publicly.

## Contributors

Listed alphabetically by surname:

- BIANDILLA, ANGELITO P.
- LAFORTEZA, JOHN PAUL A.
- MANILING, MARY GRACE
- PARAL, MARC HENRY
- VALERIO, RAYMUND C.

