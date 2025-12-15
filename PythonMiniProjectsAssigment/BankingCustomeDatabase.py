customers = {
    101: {'name':'Amit', 'type':'Savings', 'balance': 5000},
    102: {'name': 'Neha', 'type': 'Current','balance': 8000}
}

def add_customer():
    cid = int(input("Enter customer Id:"))
    name = input("Enter name:")
    acc_type = input("Enter account type:")
    balance = float(input("Enter opening balanace:"))
    
    customers[cid] ={
        'name': name,
        'type':acc_type,
        'balance':balance
    }
    print("Customer Added successfully")
    
def deposit():
    cid = int(input("Enter customer ID: "))
    amount = float(input("Enter deposit amount: "))

    if cid in customers:
        customers[cid]['balance'] += amount
        print(" Amount deposited")
    else:
        print(" Customer not found")

def withdraw():
    cid = int(input("Enter customer ID: "))
    amount = float(input("Enter withdrawal amount: "))

    if cid in customers:
        if customers[cid]['balance'] >= amount:
            customers[cid]['balance'] -= amount
            print(" Withdrawal successful")
        else:
            print(" Insufficient balance")
    else:
        print(" Customer not found")

def account_summary():
    cid = int(input("Enter customer ID: "))

    if cid in customers:
        c = customers[cid]
        print("\n--- ACCOUNT SUMMARY ---")
        print("Name:", c['name'])
        print("Account Type:", c['type'])
        print("Balance: ₹", c['balance'])
    else:
        print(" Customer not found")

while True:
    print("\n--- BANK MENU ---")
    print("1. Add Customer")
    print("2. Deposit")
    print("3. Withdraw")
    print("4. Account Summary")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_customer()
    elif choice == "2":
        deposit()
    elif choice == "3":
        withdraw()
    elif choice == "4":
        account_summary()
    elif choice == "5":
        print("Thank you!")
        break
    else:
        print(" Invalid choice")
    