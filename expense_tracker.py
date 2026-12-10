import os
from datetime import date

import pandas as pd
import matplotlib.pyplot as plt

FILE = "expenses.csv"
COLUMNS = ["Date", "Category", "Amount", "Note"]


def load_data():
    """Read expenses from the CSV file (or start empty)."""
    if os.path.exists(FILE):
        return pd.read_csv(FILE)
    return pd.DataFrame(columns=COLUMNS)


def add_expense():
    df = load_data()
    category = input("Category (Food/Travel/Shopping/Bills/Other): ").strip()
    try:
        amount = float(input("Amount: "))
    except ValueError:
        print("Please enter a valid number.")
        return
    note = input("Note (optional): ").strip()

    new_row = pd.DataFrame(
        [[str(date.today()), category, amount, note]], columns=COLUMNS
    )
    df = pd.concat([df, new_row], ignore_index=True)
    df.to_csv(FILE, index=False)
    print("Expense saved!")


def view_expenses():
    df = load_data()
    if df.empty:
        print("No expenses yet.")
    else:
        print(df.to_string(index=False))

def show_summary():
    df = load_data()
    if df.empty:
        print("No expenses yet.")
        return
    print("Total spent:", df["Amount"].sum())
    print("\nSpending by category:")
    print(df.groupby("Category")["Amount"].sum())


def show_chart():
    df = load_data()
    if df.empty:
        print("No expenses yet.")
        return
    totals = df.groupby("Category")["Amount"].sum()
    totals.plot(kind="bar", color="steelblue")
    plt.title("Spending by Category")
    plt.xlabel("Category")
    plt.ylabel("Amount (Rs)")
    plt.tight_layout()
    plt.show()


def main():
    while True:
        print("\n--- Expense Tracker ---")
        print("1. Add expense")
        print("2. View all expenses")
        print("3. Show summary")
        print("4. Show chart")
        print("5. Exit")
        choice = input("Choose (1-5): ").strip()

        if choice == "1":
            add_expense()
        elif choice == "2":
            view_expenses()
        elif choice == "3":
            show_summary()
        elif choice == "4":
            show_chart()
        elif choice == "5":
            print("Bye!")
            break
        else:
            print("Invalid choice, try again.")


if __name__ == "__main__":
    main()