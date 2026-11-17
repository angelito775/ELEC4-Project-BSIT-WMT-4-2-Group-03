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
        # TODO (VALERIO, RAYMUND C.): Read form data, call the model, show feedback, and redirect.
        raise NotImplementedError("Complete the POST /transactions route.")

    @app.post("/transactions/<int:transaction_id>/delete")
    def delete_transaction(transaction_id):
        # TODO (VALERIO, RAYMUND C.): Remove by ID, show the result, and redirect.
        raise NotImplementedError("Complete the transaction delete route.")

    return app


app = create_app()


if __name__ == "__main__":
    app.run(debug=True)
