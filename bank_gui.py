import tkinter as tk
from tkinter import messagebox
import sqlite3
import os

# Connect to your existing database
db_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "bank.db")
conn = sqlite3.connect(db_path)
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS customers (
    account_number INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    balance REAL DEFAULT 0
)
""")
conn.commit()


# Create account
def create_account():
    name = name_entry.get().strip()

    if not name:
        messagebox.showerror("Error", "Please enter customer name")
        return

    cursor.execute(
        "INSERT INTO customers (name, balance) VALUES (?, ?)",
        (name, 0)
    )
    conn.commit()

    account_number = cursor.lastrowid
    messagebox.showinfo(
        "Success",
        f"Account created successfully!\nAccount Number: {account_number}"
    )
    name_entry.delete(0, tk.END)


# Deposit money
def deposit_money():
    try:
        account = int(account_entry.get())
        amount = float(amount_entry.get())

        if amount <= 0:
            raise ValueError

        cursor.execute(
            "SELECT balance FROM customers WHERE account_number = ?",
            (account,)
        )
        result = cursor.fetchone()

        if result is None:
            messagebox.showerror("Error", "Account not found")
            return

        cursor.execute(
            "UPDATE customers SET balance = balance + ? WHERE account_number = ?",
            (amount, account)
        )
        conn.commit()

        messagebox.showinfo("Success", f"₹{amount:.2f} deposited successfully!")

    except ValueError:
        messagebox.showerror("Error", "Enter a valid account number and amount")

    amount_entry.delete(0, tk.END)


# Withdraw money
def withdraw_money():
    try:
        account = int(account_entry.get())
        amount = float(amount_entry.get())

        if amount <= 0:
            raise ValueError

        cursor.execute(
            "SELECT balance FROM customers WHERE account_number = ?",
            (account,)
        )
        result = cursor.fetchone()

        if result is None:
            messagebox.showerror("Error", "Account not found")
            return

        if amount > result[0]:
            messagebox.showerror("Error", "Insufficient balance")
            return

        cursor.execute(
            "UPDATE customers SET balance = balance - ? WHERE account_number = ?",
            (amount, account)
        )
        conn.commit()

        messagebox.showinfo("Success", f"₹{amount:.2f} withdrawn successfully!")

    except ValueError:
        messagebox.showerror("Error", "Enter a valid account number and amount")

    amount_entry.delete(0, tk.END)


# Check balance
def check_balance():
    try:
        account = int(account_entry.get())

        cursor.execute(
            "SELECT name, balance FROM customers WHERE account_number = ?",
            (account,)
        )
        result = cursor.fetchone()

        if result:
            messagebox.showinfo(
                "Account Balance",
                f"Customer: {result[0]}\nBalance: ₹{result[1]:.2f}"
            )
        else:
            messagebox.showerror("Error", "Account not found")

    except ValueError:
        messagebox.showerror("Error", "Enter a valid account number")


# Main application window
root = tk.Tk()
root.title("Bank Management System")
root.geometry("500x570")
root.configure(bg="#edf2f7")
root.resizable(False, False)

# Heading
heading = tk.Label(
    root,
    text="BANK MANAGEMENT SYSTEM",
    font=("Arial", 18, "bold"),
    bg="#123456",
    fg="white",
    pady=20
)
heading.pack(fill="x")

# Create account section
tk.Label(
    root, text="CREATE NEW ACCOUNT",
    font=("Arial", 13, "bold"),
    bg="#edf2f7", fg="#123456"
).pack(pady=(20, 8))

tk.Label(root, text="Customer Name", bg="#edf2f7").pack()

name_entry = tk.Entry(root, font=("Arial", 12), width=30)
name_entry.pack(pady=5)

tk.Button(
    root, text="Create Account",
    command=create_account,
    bg="#123456", fg="white",
    width=20, font=("Arial", 10, "bold")
).pack(pady=8)

# Banking operations section
tk.Label(
    root, text="BANKING OPERATIONS",
    font=("Arial", 13, "bold"),
    bg="#edf2f7", fg="#123456"
).pack(pady=(20, 8))

tk.Label(root, text="Account Number", bg="#edf2f7").pack()

account_entry = tk.Entry(root, font=("Arial", 12), width=30)
account_entry.pack(pady=5)

tk.Label(root, text="Amount (₹)", bg="#edf2f7").pack()

amount_entry = tk.Entry(root, font=("Arial", 12), width=30)
amount_entry.pack(pady=5)

# Buttons
tk.Button(
    root, text="Deposit Money",
    command=deposit_money,
    bg="#16834a", fg="white",
    width=22, font=("Arial", 10, "bold")
).pack(pady=6)

tk.Button(
    root, text="Withdraw Money",
    command=withdraw_money,
    bg="#c0392b", fg="white",
    width=22, font=("Arial", 10, "bold")
).pack(pady=6)

tk.Button(
    root, text="Check Balance",
    command=check_balance,
    bg="#2874a6", fg="white",
    width=22, font=("Arial", 10, "bold")
).pack(pady=6)

tk.Label(
    root,
    text="Mini Project | Python + SQLite",
    bg="#edf2f7", fg="gray",
    font=("Arial", 9)
).pack(pady=18)

root.mainloop()