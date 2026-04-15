import json
import os

FILE_NAME = "expenses.json"

# Load data
def load_data():
    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, "r") as file:
            return json.load(file)
    return []

# Save data
def save_data(data):
    with open(FILE_NAME, "w") as file:
        json.dump(data, file, indent=4)

# Add expense
def add_expense():
    amount = float(input("Enter amount: "))
    category = input("Enter category (food/travel/etc): ")
    
    data = load_data()
    data.append({"amount": amount, "category": category})
    save_data(data)
    
    print("✅ Expense added successfully!")

# View expenses
def view_expenses():
    data = load_data()
    total = 0
    
    for expense in data:
        print(f"{expense['category']} - ₹{expense['amount']}")
        total += expense['amount']
    
    print(f"\n💰 Total Expense: ₹{total}")

# Main menu
while True:
    print("\n1. Add Expense")
    print("2. View Expenses")
    print("3. Exit")
    
    choice = input("Choose option: ")
    
    if choice == "1":
        add_expense()
    elif choice == "2":
        view_expenses()
    elif choice == "3":
        break
    else:
        print("❌ Invalid choice")