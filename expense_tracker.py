import json
import os

FILE_NAME = "expenses.json"


def load_expenses():
    if not os.path.exists(FILE_NAME):
        return []
    with open(FILE_NAME, "r") as file:
        return json.load(file)


def save_expenses(expenses):
    with open(FILE_NAME, "w") as file:
        json.dump(expenses, file, indent=2)


def add_expense(expenses, name, amount):
    expenses.append({"name": name, "amount": amount})
    save_expenses(expenses)


def total_spent(expenses):
    return sum(expense["amount"] for expense in expenses)


def main():
    expenses = load_expenses()
    while True:
        print("\n1. Add expense")
        print("2. View expenses")
        print("3. Total spent")
        print("4. Exit")
        choice = input("Choose an option: ")
        if choice == "1":
            name = input("Expense name: ")
            amount = float(input("Amount: "))
            add_expense(expenses, name, amount)
            print("Expense added.")
        elif choice == "2":
            if not expenses:
                print("No expenses yet.")
            for expense in expenses:
                print(f"{expense['name']}: {expense['amount']:.2f}")
        elif choice == "3":
            print(f"Total spent: {total_spent(expenses):.2f}")
        elif choice == "4":
            break
        else:
            print("Please choose 1, 2, 3 or 4.")


if __name__ == "__main__":
    main()
