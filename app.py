import os
import secrets

from flask import Flask, flash, redirect, render_template, request, url_for

from models import ExpenseTracker


def create_app(tracker=None):
    app = Flask(__name__)
    app.config["SECRET_KEY"] = os.environ.get("FLASK_SECRET_KEY") or secrets.token_hex(32)
    expense_tracker = tracker if tracker is not None else ExpenseTracker()

    @app.get("/")
    def index():
        totals = expense_tracker.get_totals()
        return render_template(
            "index.html",
            transactions=expense_tracker.transactions,
            totals=totals,
        )

    @app.post("/transactions")
    def add_transaction():
        try:
            expense_tracker.add_transaction(
                request.form.get("kind", ""),
                request.form.get("description", ""),
                request.form.get("amount", ""),
                request.form.get("category", ""),
            )
        except ValueError as error:
            flash(str(error), "error")
        else:
            flash("Transaction added successfully.", "success")

        return redirect(url_for("index"))

    @app.post("/transactions/<int:transaction_id>/delete")
    def delete_transaction(transaction_id):
        if expense_tracker.remove_transaction(transaction_id):
            flash("Transaction removed successfully.", "success")
        else:
            flash("Transaction not found.", "error")

        return redirect(url_for("index"))

    return app


app = create_app()


if __name__ == "__main__":
    app.run(debug=True)
