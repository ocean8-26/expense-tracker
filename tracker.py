import json
from datetime import datetime

DATA_FILE = "data.json"

def load_data():
    try:
        with open(DATA_FILE, "r") as file:
            return json.load(file)
    except FileNotFoundError:
        return []

def save_data(data):
    with open(DATA_FILE, "w") as file:
        json.dump(data, file, indent=4)

def add_expense(amount, category, note=""):
    data = load_data()
    expense = {
        "amount": amount,
        "category": category,
        "note": note,
        "date": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    }
    data.append(expense)
    save_data(data)
    print(f"Added expense: {amount} in {category}")

def list_expenses():
    data = load_data()
    if not data:
        print("No expenses yet. Add one first!")
        return
    print("\nExpense List:")
    for i, expense in enumerate(data, 1):
        print(f"{i}. {expense['date']} - ₹{expense['amount']} [{expense['category']}] {expense['note']}")
    print()

def total_spent():
    data = load_data()
    total = sum(item["amount"] for item in data)
    print(f"Total spent: ₹{total}")

def main():
    while True:
        print("\nExpense Tracker Menu:")
        print("1. Add expense")
        print("2. View all expenses")
        print("3. View total spent")
        print("4. Exit")

        choice = input("Choose an option (1-4): ")

        if choice == "1":
            try:
                amount = float(input("Enter amount: "))
                category = input("Enter category: ")
                note = input("Enter note (optional): ")
                add_expense(amount, category, note)
            except ValueError:
                print("Invalid amount! Please enter a number.")
        elif choice == "2":
            list_expenses()
        elif choice == "3":
            total_spent()
        elif choice == "4":
            print("Bye Bye")
            break
        else:
            print("Invalid choice. Try again.")

if __name__ == "__main__":
    main()