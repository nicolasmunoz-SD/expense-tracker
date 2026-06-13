import json
import os
import sys
from datetime import date

sys.stdout.reconfigure(encoding='utf-8')

DATA_FILE = "data.json"

def load_data():
    """Loads transactions from the JSON file. Returns a list."""
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, 'r') as f:
            return json.load(f)
    return []


def save_data(transactions):
    """Saves the transactions list to the JSON file."""
    with open(DATA_FILE, 'w') as f:
        json.dump(transactions, f, indent=4)


from datetime import date

def get_valid_amount():
    """Asks the user for a valid positive number. Keeps asking until it gets one."""
    while True:
        try:
            amount = float(input("Amount: $"))
            if amount <= 0:
                print("Amount must be greater than zero.")
            else:
                return amount
        except ValueError:
            print("Invalid input. Please enter a number.")


def add_transaction(transactions):
    """Asks the user for details and adds a new transaction to the list."""
    print("\n--- Add Transaction ---")
    
    # Get type
    while True:
        t_type = input("Type (income/expense): ").lower().strip()
        if t_type in ("income", "expense"):
            break
        print("Please enter 'income' or 'expense'.")
    
    # Get amount
    amount = get_valid_amount()
    
    # Get category
    category = input("Category (e.g. food, transport, salary): ").lower().strip()
    
    # Get description
    description = input("Description: ").strip()
    
    # Build the transaction
    transaction = {
        "type": t_type,
        "amount": amount,
        "category": category,
        "description": description,
        "date": str(date.today())
    }
    
    transactions.append(transaction)
    print(f"\n{t_type.capitalize()} of ${amount:.2f} added successfully.")


def view_transactions(transactions):
    """Displays all transactions in a formatted list."""
    print("\n--- All Transactions ---")
    
    if len(transactions) == 0:
        print("No transactions recorded yet.")
        return
    
    for i, transaction in enumerate(transactions, start=1):
        t_type = transaction["type"].capitalize()
        amount = transaction["amount"]
        category = transaction["category"].capitalize()
        description = transaction["description"]
        date = transaction["date"]
        
        print(f"{i}. [{date}] {t_type} - {category} - {description}: ${amount:.2f}")
    
    print(f"\nTotal records: {len(transactions)}")

def view_summary(transactions):
    """Displays total income, total expenses, and current balance."""
    print("\n--- Summary ---")

    if len(transactions) == 0:
        print("No transactions recorded yet.")
        return

    total_income = 0
    total_expenses = 0

    for transaction in transactions:
        if transaction["type"] == "income":
            total_income += transaction["amount"]
        elif transaction["type"] == "expense":
            total_expenses += transaction["amount"]

    balance = total_income - total_expenses

    print(f"Total Income:    ${total_income:.2f}")
    print(f"Total Expenses:  ${total_expenses:.2f}")
    print(f"Current Balance: ${balance:.2f}")

    if balance < 0:
        print("Warning: You are spending more than you earn!")
    elif balance == 0:
        print("You are breaking even.")
    else:
        print("You are within budget.")

def view_by_category(transactions):
    """Groups and displays total expenses by category."""
    print("\n--- Expenses by Category ---")

    if len(transactions) == 0:
        print("No transactions recorded yet.")
        return

    categories = {}

    for transaction in transactions:
        if transaction["type"] == "expense":
            category = transaction["category"]
            if category in categories:
                categories[category] += transaction["amount"]
            else:
                categories[category] = transaction["amount"]

    if len(categories) == 0:
        print("No expenses recorded yet.")
        return

    for category, total in categories.items():
        print(f"{category.capitalize()}: ${total:.2f}")

def delete_transaction(transactions):
    """Deletes a transaction by its number."""
    print("\n--- Delete Transaction ---")

    if len(transactions) == 0:
        print("No transactions recorded yet.")
        return

    view_transactions(transactions)

    while True:
        try:
            number = int(input("\nEnter the number of the transaction to delete (0 to cancel): "))
            if number == 0:
                print("Cancelled.")
                return
            elif 1 <= number <= len(transactions):
                removed = transactions.pop(number - 1)
                print(f"\nDeleted: {removed['description']} - ${removed['amount']:.2f}")
                return
            else:
                print(f"Please enter a number between 1 and {len(transactions)}.")
        except ValueError:
            print("Invalid input. Please enter a number.")

def show_menu():
    """Displays the main menu options."""
    print("\n=== Personal Expense Tracker ===")
    print("1. Add transaction")
    print("2. View all transactions")
    print("3. View summary")
    print("4. View expenses by category")
    print("5. Delete transaction")
    print("6. Exit")


def main():
    print("Welcome to your Personal Expense Tracker!")
    transactions = load_data()
    print(f"Loaded {len(transactions)} transaction(s).")

    while True:
        show_menu()
        option = input("\nChoose an option (1-6): ").strip()

        if option == "1":
            add_transaction(transactions)
            save_data(transactions)
        elif option == "2":
            view_transactions(transactions)
        elif option == "3":
            view_summary(transactions)
        elif option == "4":
            view_by_category(transactions)
        elif option == "5":
            delete_transaction(transactions)
            save_data(transactions)
        elif option == "6":
            save_data(transactions)
            print("\nData saved. Goodbye!")
            break
        else:
            print("Invalid option. Please choose a number between 1 and 6.")



if __name__ == '__main__':

    main()