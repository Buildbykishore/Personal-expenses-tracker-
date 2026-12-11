
import csv
import os
from datetime import date

FILE_NAME = "expenses.csv"

# Create CSV file if it doesn't exist
def initialize_file():
    if not os.path.exists(FILE_NAME):
        with open(FILE_NAME, "w", newline="") as file:
            writer = csv.writer(file)
            writer.writerow(["Date", "Category", "Description", "Amount"])


# Add expense
def add_expense():
    print("\n--- Add Expense ---")

    expense_date = input("Enter date (YYYY-MM-DD) or press Enter for today: ")
    if expense_date == "":
        expense_date = str(date.today())

    category = input("Enter category: ").strip().title()
    description = input("Enter description: ").strip()

    try:
        amount = float(input("Enter amount: "))

        if amount <= 0:
            print("Amount must be greater than zero.")
            return

        with open(FILE_NAME, "a", newline="") as file:
            writer = csv.writer(file)
            writer.writerow([expense_date, category, description, amount])

        print("Expense added successfully!")

    except ValueError:
        print("Invalid amount!")


# View all expenses
def view_expenses():
    print("\n--- All Expenses ---")

    with open(FILE_NAME, "r", newline="") as file:
        reader = csv.DictReader(file)

        expenses = list(reader)

        if not expenses:
            print("No expenses found.")
            return

        for expense in expenses:
            print(
                expense["Date"],
                "|", expense["Category"],
                "|", expense["Description"],
                "| ₹", expense["Amount"]
            )


# Filter expenses by category
def filter_expenses():
    category = input("Enter category to filter: ").strip().title()

    with open(FILE_NAME, "r", newline="") as file:
        reader = csv.DictReader(file)
        found = False

        for expense in reader:
            if expense["Category"].lower() == category.lower():
                print(expense)
                found = True

        if not found:
            print("No expenses found in this category.")


# Category summary
def category_summary():
    summary = {}

    with open(FILE_NAME, "r", newline="") as file:
        reader = csv.DictReader(file)

        for expense in reader:
            category = expense["Category"]
            amount = float(expense["Amount"])

            summary[category] = summary.get(category, 0) + amount

    print("\n--- Category Summary ---")

    if not summary:
        print("No expenses available.")
        return

    for category, total in summary.items():
        print(f"{category}: ₹{total:.2f}")

    print("------------------------")
    print(f"Total Spending: ₹{sum(summary.values()):.2f}")


# Main menu
initialize_file()

while True:
    print("\n==============================")
    print(" PERSONAL EXPENSE TRACKER")
    print("==============================")

    print("1. Add Expense")
    print("2. View Expenses")
    print("3. Filter by Category")
    print("4. Category Summary")
    print("5. Exit")

    choice = input("\nEnter your choice: ")

    if choice == "1":
        add_expense()

    elif choice == "2":
        view_expenses()

    elif choice == "3":
        filter_expenses()

    elif choice == "4":
        category_summary()

    elif choice == "5":
        print("Thank you for using Expense Tracker!")
        break

    else:
        print("Invalid choice! Try again.")
      
