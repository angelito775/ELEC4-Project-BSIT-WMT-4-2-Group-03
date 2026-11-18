import os
import secrets

from flask import Flask, flash, redirect, render_template, request, url_for

from models import ExpenseTracker


def create_app(tracker=None):
    # TODO (PARAL, MARC HENRY): Review the app factory setup and tracker dependency wiring.
    app = Flask(__name__)
    app.config["SECRET_KEY"] = os.environ.get("FLASK_SECRET_KEY") or secrets.token_hex(32)
    expense_tracker = tracker if tracker is not None else ExpenseTracker()

    @app.get("/")
    def index():
        # TODO (PARAL, MARC HENRY): Render the dashboard with the tracker's transactions and totals.
        raise NotImplementedError("Complete the GET / dashboard route.")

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
