import unittest
from decimal import Decimal

from app import create_app
from models import ExpenseTracker


class ExpenseTrackerTests(unittest.TestCase):
    def setUp(self):
        self.tracker = ExpenseTracker()

    def test_income_and_expenses_update_balance(self):
        self.tracker.add_transaction("income", "Pay", "1000", "Work")
        self.tracker.add_transaction("expense", "Lunch", "250", "Food")

        self.assertEqual(
            self.tracker.get_totals(),
            {
                "income": Decimal("1000.00"),
                "expenses": Decimal("250.00"),
                "balance": Decimal("750.00"),
            },
        )

    def test_invalid_transactions_are_rejected(self):
        for amount in ("-50", "0", "not-a-number", "1.999"):
            with self.subTest(amount=amount):
                with self.assertRaises(ValueError):
                    self.tracker.add_transaction("expense", "Item", amount, "Other")
        self.assertEqual(self.tracker.transactions, [])

    def test_blank_description_and_category_are_rejected(self):
        with self.assertRaisesRegex(ValueError, "Description"):
            self.tracker.add_transaction("expense", "  ", "10", "Other")
        with self.assertRaisesRegex(ValueError, "Category"):
            self.tracker.add_transaction("expense", "Item", "10", "  ")
        self.assertEqual(self.tracker.transactions, [])

    def test_invalid_transaction_type_is_rejected(self):
        with self.assertRaisesRegex(ValueError, "income or expense"):
            self.tracker.add_transaction("transfer", "Item", "10", "Other")

    def test_remove_transaction_by_id(self):
        transaction = self.tracker.add_transaction("income", "Pay", "1000", "Work")

        self.assertTrue(self.tracker.remove_transaction(transaction.id))
        self.assertFalse(self.tracker.remove_transaction(transaction.id))
        self.assertEqual(self.tracker.get_totals()["income"], Decimal("0.00"))

    def test_cent_precision_is_preserved(self):
        self.tracker.add_transaction("income", "Refund", "1.25", "Other")

        self.assertEqual(self.tracker.get_totals()["balance"], Decimal("1.25"))


class ExpenseTrackerRouteTests(unittest.TestCase):
    def setUp(self):
        self.tracker = ExpenseTracker()
        self.app = create_app(self.tracker)
        self.app.config["TESTING"] = True
        self.client = self.app.test_client()

    def test_form_submission_and_removal(self):
        response = self.client.post(
            "/transactions",
            data={
                "kind": "income",
                "description": "Allowance",
                "amount": "1000",
                "category": "School",
            },
            follow_redirects=True,
        )

        self.assertIn(b"Allowance", response.data)
        self.assertIn(b"1000.00", response.data)

        response = self.client.post("/transactions/1/delete", follow_redirects=True)
        self.assertIn(b"No transactions yet", response.data)

    def test_invalid_form_shows_message_without_saving(self):
        response = self.client.post(
            "/transactions",
            data={
                "kind": "expense",
                "description": "Coffee",
                "amount": "-50",
                "category": "Food",
            },
            follow_redirects=True,
        )

        self.assertIn(b"Amount must be positive", response.data)
        self.assertEqual(self.tracker.transactions, [])


if __name__ == "__main__":
    unittest.main()
