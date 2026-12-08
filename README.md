# Fundora — Personal Expense Tracker

## Overview

Fundora is a Flask app for recording personal income and expenses. It uses Bootstrap 5.3.3 for form controls, buttons, and alerts, with custom CSS for the dashboard's visual style. Bootstrap is loaded from a CDN, so an internet connection is needed to load its styles.

## Group / members

- **Group:** [Group_03]
- **Section:** [BSIT-WMT-4-2]
- **Members (alphabetical by surname):**
  1. BIANDILLA, ANGELITO P.
  2. LAFORTEZA, JOHN PAUL A.
  3. MANILING, MARY GRACE
  4. PARAL, MARC HENRY
  5. VALERIO, RAYMUND C.



## Features

- Add income or expenses with a description, amount, and category.
- View all transactions and calculate total income, total expenses, and remaining balance.
- Remove a transaction using its unique ID.
- Validate transaction type, required fields, and positive amounts with at most two decimal places.
- Display readable success and validation messages.

## Class and application flow

The `Transaction` class represents one entry with an ID, type, description, amount, and category. The `ExpenseTracker` class stores a list of transactions and provides `add_transaction()`, `remove_transaction()`, and `get_totals()` methods. It validates entries and uses Python's `Decimal` type for accurate currency calculations.

Flask handles the dashboard with `GET /` and transaction operations with `POST /transactions` and `POST /transactions/<transaction_id>/delete`. Jinja2 renders the totals and recent transaction table.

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

The development server runs locally at <http://127.0.0.1:5000>.

## How to use

1. Select whether the entry is income or an expense.
2. Enter a description, a positive amount in pesos, and a category.
3. Select **Add transaction** to update the table and totals.
4. Select **Remove** beside an entry to delete it.

The remaining balance is total income minus total expenses. The app uses Flask routes for GET/POST requests and Jinja2 templates to display the transaction list and summaries.

## Test evidence

Automated tests use Python's built-in `unittest` framework and Flask's test client. Run them from the project directory:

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

| Member | Assigned contribution |
|---|---|
| BIANDILLA, ANGELITO P. | Project integration and repository setup; initial `Transaction` and `ExpenseTracker` model; Bootstrap interface implementation; README and documentation; bug fixes. |
| LAFORTEZA, JOHN PAUL A. | Implemented `ExpenseTracker.add_transaction()` and input validation for transaction type, description, category, amount, and blank values. |
| MANILING, MARY GRACE | Implemented `remove_transaction()` and `get_totals()` for record removal and income, expense, and balance calculations. |
| PARAL, MARC HENRY | Implemented the dashboard route and user-interface data flow for displaying transaction records and totals. |
| VALERIO, RAYMUND C. | Implemented Flask transaction routes and amount validation, including currency precision and invalid numeric values. |

## Demonstration video assignments

| Member | Full role and what to present |
|---|---|
| JOHN PAUL A. LAFORTEZA | Introduce the group and project: “Our project is Fundora, a personal expense tracker.” Explain the goal: record income and expenses, see totals and balance, and remove entries. Briefly mention the app uses Python, Flask, HTML, and Jinja2. |
| ANGELITO P. BIANDILLA | Explain the model in `models.py`. Show `Transaction` and its fields: ID, type, description, amount, and category. Explain `ExpenseTracker` and that `add_transaction()` validates entries, `get_totals()` calculates income, expenses, and balance, and `remove_transaction()` deletes a record by ID. |
| MARY GRACE MANILING | Walk through `app.py`. Explain the dashboard `GET /` route, the `POST /transactions` route that reads form fields and calls the Python model, and the delete route that removes the transaction ID. Mention validation errors are shown to the user and unsuccessful submissions are not saved. |
| MARC HENRY PARAL | Show the form and dashboard in `index.html`. Explain how Jinja2 displays the formatted balance with `%.2f`, renders a `for` loop of transactions, and displays the empty-state message when no records exist. |
| RAYMUND C. VALERIO | Start at the empty dashboard. Add ₱1,000.00 income with a description and category, then add ₱250.00 expense. Show that the balance becomes ₱750.00. Remove a transaction and show it disappear. Then test evidence for invalid amounts and missing descriptions. |
| JOHN PAUL A. LAFORTEZA | Summarize the test results and explain that transactions remain in memory only and reset when the app restarts. Thank the audience and close the presentation. |

For the invalid-input part, the browser may block a negative amount before Flask receives it. If that happens, show the automated test evidence (`tests/test_app.py`) instead and run the test with `python -m unittest discover -s tests -v`.

