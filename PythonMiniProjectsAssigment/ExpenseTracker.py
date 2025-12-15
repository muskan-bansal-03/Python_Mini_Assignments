expenses = []

def add_expense():
    date = input("Enter date (DD-MM-YYYY): ")
    category = input("Enter category: ")
    amount = float(input("Enter amount: "))

    expense = {
        'date': date,
        'category': category,
        'amount': amount
    }

    expenses.append(expense)
    print(" Expense added successfully")

def show_expenses():
    if not expenses:
        print("No expenses recorded")
        return

    print("\n--- ALL EXPENSES ---")
    for e in expenses:
        print(e['date'], "-", e['category'], "- ₹", e['amount'])

def category_total():
    category = input("Enter category name: ")
    total = 0

    for e in expenses:
        if e['category'].lower() == category.lower():
            total += e['amount']

    print("Total expense for", category, "is ₹", total)

while True:
    print("\n--- EXPENSE TRACKER MENU ---")
    print("1. Add Expense")
    print("2. Show Expenses")
    print("3. Category-wise Total")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_expense()
    elif choice == "2":
        show_expenses()
    elif choice == "3":
        category_total()
    elif choice == "4":
        print("Thank you!")
        break
    else:
        print(" Invalid choice")
