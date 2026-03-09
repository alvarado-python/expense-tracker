# expense-tracker
Simple expense tracker built with Python and SQLite
import sqlite3

conn = sqlite3.connect("expenses.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS expenses (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    description TEXT,
    amount REAL
)
""")

conn.commit()

def add_expense(description, amount):
    cursor.execute("INSERT INTO expenses (description, amount) VALUES (?, ?)", (description, amount))
    conn.commit()

def view_expenses():
    cursor.execute("SELECT * FROM expenses")
    rows = cursor.fetchall()

    for row in rows:
        print(row[0], "-", row[1], "- $", row[2])

def total_expenses():
    cursor.execute("SELECT SUM(amount) FROM expenses")
    total = cursor.fetchone()[0]

    if total:
        print("Total spent: $", total)
    else:
        print("No expenses recorded")

while True:
    print("\n1 Add Expense")
    print("2 View Expenses")
    print("3 Show Total")
    print("4 Exit")

    choice = input("Choose option: ")

    if choice == "1":
        description = input("Expense description: ")
        amount = float(input("Amount: "))
        add_expense(description, amount)

    elif choice == "2":
        view_expenses()

    elif choice == "3":
        total_expenses()

    elif choice == "4":
        break

    else:
        print("Invalid option")
