from decimal import Decimal


class Transaction:
    def __init__(self, id, kind, description, amount, category):
        self.id = id
        self.kind = kind
        self.description = description
        self.amount = amount
        self.category = category


class ExpenseTracker:
    def __init__(self):
        # TODO (BIANDILLA, ANGELITO P.): Initialize transaction storage and a unique ID sequence.
        pass

    def add_transaction(self, kind, description, amount, category):
        # TODO (LAFORTEZA, JOHN PAUL A.): Validate input, create a Transaction, store it, and return it.
        raise NotImplementedError("Complete ExpenseTracker.add_transaction().")

    def remove_transaction(self, transaction_id):
        # TODO (MANILING, MARY GRACE): Remove the matching transaction and report whether it was found.
        raise NotImplementedError("Complete ExpenseTracker.remove_transaction().")

    def get_totals(self):
        # TODO (MANILING, MARY GRACE): Calculate income, expenses, and balance using Decimal.
        raise NotImplementedError("Complete ExpenseTracker.get_totals().")
