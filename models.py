from decimal import Decimal, InvalidOperation
from itertools import count


class Transaction:
    def __init__(self, id, kind, description, amount, category):
        self.id = id
        self.kind = kind
        self.description = description
        self.amount = amount
        self.category = category


class ExpenseTracker:
    def __init__(self):
        self.transactions = []
        self._ids = count(1)

    def add_transaction(self, kind, description, amount, category):
        cleaned_kind = "" if kind is None else str(kind).strip().lower()
        if cleaned_kind not in {"income", "expense"}:
            raise ValueError("Transaction type must be income or expense.")

        cleaned_description = "" if description is None else str(description).strip()
        if not cleaned_description:
            raise ValueError("Description is required.")

        cleaned_category = "" if category is None else str(category).strip()
        if not cleaned_category:
            raise ValueError("Category is required.")

        raw_amount = "" if amount is None else str(amount).strip()
        if not raw_amount:
            raise ValueError("Amount is required.")

        try:
            parsed_amount = Decimal(raw_amount)
        except InvalidOperation as exc:
            raise ValueError("Amount must be a valid number.") from exc

        if not parsed_amount.is_finite():
            raise ValueError("Amount must be a valid number.")

        if parsed_amount <= 0:
            raise ValueError("Amount must be greater than zero.")

        amount_tuple = parsed_amount.as_tuple()
        extra_decimal_places = -2 - amount_tuple.exponent
        if extra_decimal_places > 0 and any(amount_tuple.digits[-extra_decimal_places:]):
            raise ValueError("Amount must not include fractions of a cent.")

        transaction = Transaction(
            id=next(self._ids),
            kind=cleaned_kind,
            description=cleaned_description,
            amount=parsed_amount,
            category=cleaned_category,
        )
        self.transactions.append(transaction)
        return transaction

    def remove_transaction(self, transaction_id):
        for index, txn in enumerate(self.transactions):
            if txn.get("id") == transaction_id:
                self.transactions.pop(index)
                return True
        return False

    def get_totals(self):
    
        income = Decimal("0.00")
        expenses = Decimal("0.00")

        for txn in self.transactions:
            amount = Decimal(str(txn.get("amount", "0")))
            txn_type = str(txn.get("type", "")).lower()

            if txn_type == "income":
                income += amount
            elif txn_type == "expense":
                expenses += amount

        balance = income - expenses
        return {
            "income": income,
            "expenses": expenses,
            "balance": balance,
        }
