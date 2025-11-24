# expense_tracker.py
import csv
import os
from datetime import datetime
from collections import defaultdict

CSV_FILE = "expenses.csv"
FIELDNAMES = ["date", "item", "category", "amount"]

def load_expenses(filename=CSV_FILE):
    expenses = []
    if not os.path.exists(filename):
        return expenses
    with open(filename, newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            # normalize types
            try:
                amount = float(row.get("amount", 0))
            except ValueError:
                amount = 0.0
            expenses.append({
                "date": row.get("date", ""),
                "item": row.get("item", ""),
                "category": row.get("category", ""),
                "amount": amount
            })
    return expenses

def save_expense(entry, filename=CSV_FILE):
    file_exists = os.path.exists(filename)
    with open(filename, "a", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=FIELDNAMES)
        if not file_exists:
            writer.writeheader()
        writer.writerow(entry)

def add_expense(expenses):
    item = input("Item name: ").strip()
    if not item:
        print("Item name cannot be empty.")
        return

    while True:
        amt = input("Amount (e.g. 250.50): ").strip()
        try:
            amount = float(amt)
            if amount < 0:
                print("Amount cannot be negative.")
                continue
            break
        except ValueError:
            print("Please enter a valid number.")

    category = input("Category (e.g. Food, Travel, Bills): ").strip() or "Misc"
    date = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    entry = {"date": date, "item": item, "category": category, "amount": amount}
    expenses.append(entry)

    # save to CSV immediately
    try:
        save_expense(entry)
    except Exception as e:
        print("Warning: could not save to CSV:", e)
    else:
        print("Saved.")

def show_all(expenses):
    if not expenses:
        print("No expenses recorded yet.")
        return
    print("\nAll expenses:")
    print("-" * 50)
    for e in expenses:
        print(f"{e['date']} | {e['category']:10} | {e['item'][:25]:25} | ₹{e['amount']:.2f}")
    print("-" * 50)

def summary(expenses):
    total = sum(e["amount"] for e in expenses)
    by_cat = defaultdict(float)
    for e in expenses:
        by_cat[e["category"]] += e["amount"]

    print("\nSummary")
    print("-" * 30)
    print(f"Total spent : ₹{total:.2f}")
    print("By category:")
    for cat, amt in sorted(by_cat.items(), key=lambda x: -x[1]):
        print(f"  {cat:15}: ₹{amt:.2f}")

def export_csv(expenses, filename="expenses_export.csv"):
    try:
        with open(filename, "w", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=FIELDNAMES)
            writer.writeheader()
            for e in expenses:
                writer.writerow(e)
        print("Exported to", filename)
    except Exception as e:
        print("Export failed:", e)

def menu():
    expenses = load_expenses()
    while True:
        print("\nExpense Tracker — Menu")
        print("1) Add expense")
        print("2) Show all expenses")
        print("3) Summary (total & category)")
        print("4) Export all to CSV (expenses_export.csv)")
        print("5) Quit")
        choice = input("Choose (1-5): ").strip()
        if choice == "1":
            add_expense(expenses)
        elif choice == "2":
            show_all(expenses)
        elif choice == "3":
            summary(expenses)
        elif choice == "4":
            export_csv(expenses)
        elif choice == "5":
            print("Bye!")
            break
        else:
            print("Invalid choice. Try again.")

if __name__ == "__main__":
    menu()
