from flask import Flask, render_template, request
import sqlite3
import os

app = Flask(__name__)
DB_PATH=os.path.join(os.path.dirname(__file__),"bank.db")
def init_db():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS customers (
            account_number INTEGER PRIMARY KEY,
            name TEXT NOT NULL,
            balance REAL DEFAULT 0
        )
    """)
    conn.commit()
    conn.close()

init_db()

# Connect to existing database
DB_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "bank.db")


def get_connection():
    return sqlite3.connect(DB_PATH)


# Home page
@app.route("/")
def home():
    return render_template("index.html")


# Create account
@app.route("/create", methods=["POST"])
def create_account():
    name = request.form.get("name", "").strip()

    if not name:
        return render_template("index.html", message="Please enter customer name.")

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "INSERT INTO customers (name, balance) VALUES (?, ?)",
        (name, 0)
    )

    account_number = cursor.lastrowid
    conn.commit()
    conn.close()

    return render_template(
        "index.html",
        message=f"Account created successfully! Account Number: {account_number}"
    )


# Deposit money
@app.route("/deposit", methods=["POST"])
def deposit_money():
    try:
        account = int(request.form.get("account"))
        amount = float(request.form.get("amount"))

        if amount <= 0:
            raise ValueError

    except (ValueError, TypeError):
        return render_template("index.html", message="Please enter valid details.")

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "SELECT balance FROM customers WHERE account_number = ?",
        (account,)
    )
    result = cursor.fetchone()

    if result is None:
        conn.close()
        return render_template("index.html", message="Account not found.")

    cursor.execute(
        "UPDATE customers SET balance = balance + ? WHERE account_number = ?",
        (amount, account)
    )

    conn.commit()
    conn.close()

    return render_template(
        "index.html",
        message=f"₹{amount:.2f} deposited successfully!"
    )


# Withdraw money
@app.route("/withdraw", methods=["POST"])
def withdraw_money():
    try:
        account = int(request.form.get("account"))
        amount = float(request.form.get("amount"))

        if amount <= 0:
            raise ValueError

    except (ValueError, TypeError):
        return render_template("index.html", message="Please enter valid details.")

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "SELECT balance FROM customers WHERE account_number = ?",
        (account,)
    )
    result = cursor.fetchone()

    if result is None:
        conn.close()
        return render_template("index.html", message="Account not found.")

    if amount > result[0]:
        conn.close()
        return render_template("index.html", message="Insufficient balance.")

    cursor.execute(
        "UPDATE customers SET balance = balance - ? WHERE account_number = ?",
        (amount, account)
    )

    conn.commit()
    conn.close()

    return render_template(
        "index.html",
        message=f"₹{amount:.2f} withdrawn successfully!"
    )


# Check balance
@app.route("/balance", methods=["POST"])
def check_balance():
    try:
        account = int(request.form.get("account"))

    except (ValueError, TypeError):
        return render_template("index.html", message="Enter a valid account number.")

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "SELECT name, balance FROM customers WHERE account_number = ?",
        (account,)
    )

    result = cursor.fetchone()
    conn.close()

    if result is None:
        return render_template("index.html", message="Account not found.")

    return render_template(
        "index.html",
        message=f"Customer: {result[0]} | Balance: ₹{result[1]:.2f}"
    )


if __name__ == "__main__":
    app.run(debug=True)
