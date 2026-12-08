import sqlite3

# Connect to database
conn = sqlite3.connect("bank.db")
cursor = conn.cursor()

# Create customer table
cursor.execute("""
CREATE TABLE IF NOT EXISTS customers (
    account_number INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    balance REAL DEFAULT 0
)
""")

conn.commit()


# Create Account
def create_account():
    name = input("Enter customer name: ")

    cursor.execute(
        "INSERT INTO customers (name, balance) VALUES (?, ?)",
        (name, 0)
    )

    conn.commit()

    print("Account created successfully!")
    print("Account number:", cursor.lastrowid)
    # Deposit Money
def deposit_money():
    account_number = int(input("Enter account number: "))
    amount = float(input("Enter deposit amount: "))

    cursor.execute(
        "SELECT balance FROM customers WHERE account_number = ?",
        (account_number,)
    )

    result = cursor.fetchone()

    if result:
        if amount > 0:
            new_balance = result[0] + amount

            cursor.execute(
                "UPDATE customers SET balance = ? WHERE account_number = ?",
                (new_balance, account_number)
            )

            conn.commit()
            print("Money deposited successfully!")
            print("New balance:", new_balance)
        else:
            print("Enter a valid amount.")
    else:
        print("Account not found.")
        # Withdraw Money
def withdraw_money():
    account_number = int(input("Enter account number: "))
    amount = float(input("Enter withdrawal amount: "))

    cursor.execute(
        "SELECT balance FROM customers WHERE account_number = ?",
        (account_number,)
    )

    result = cursor.fetchone()

    if result:
        if amount > 0 and amount <= result[0]:
            new_balance = result[0] - amount

            cursor.execute(
                "UPDATE customers SET balance = ? WHERE account_number = ?",
                (new_balance, account_number)
            )

            conn.commit()

            print("Withdrawal successful!")
            print("Remaining balance:", new_balance)

        else:
            print("Insufficient balance or invalid amount.")

    else:
        print("Account not found.")
        # Check Balance
def check_balance():
    account_number = int(input("Enter account number: "))

    cursor.execute(
        "SELECT balance FROM customers WHERE account_number = ?",
        (account_number,)
    )

    result = cursor.fetchone()

    if result:
        print("Your current balance is:", result[0])
    else:
        print("Account not found.")


# Main Menu
while True:
    print("\n===== WELCOME TO OUR BANK =====")
    print("1. Create Account")
    print("2. Deposit Money")
    print("3. Withdraw Money")
    print("4. Check Balance")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        create_account()

    elif choice =="2":
        deposit_money()

    elif choice =="3":
        withdraw_money()

    elif choice =="4":
        check_balance()

    elif choice == "5":
        print("Thank you for visiting!")
        break

    else:
        print("Invalid choice. Try again.")

conn.close()