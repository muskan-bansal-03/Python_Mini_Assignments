ledger = []
balance = 0

def deposit():
    global balance
    amount = int(input("Enter deposit amount"))
    date = input("Enter date:")
    
    balance += amount 
    ledger.append({"date": date, "type":"Deposit","amount": amount})
    
    print("Amount Deposited Successfully")
    
def withdraw():
    global balance
    amount = int(input("Enter withdrawal amount: "))
    date = input("Enter date: ")

    if amount <= balance:
        balance -= amount
        ledger.append({"date": date, "type": "Withdraw", "amount": amount})
        print(" Withdrawal successful")
    else:
        print(" Insufficient balance")

def show_history():
    if not ledger:
        print("No transactions yet")
    else:
        print("\n--- TRANSACTION HISTORY ---")
        for t in ledger:
            print(t["date"], "-", t["type"], "-", t["amount"])

def show_balance():
    print("Current Balance:", balance)
    
while True:
    print("\n--- BANKING LEDGER MENU ---")
    print("1. Deposit")
    print("2. Withdraw")
    print("3. Transaction History")
    print("4. Balance")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        deposit()
    elif choice == "2":
        withdraw()
    elif choice == "3":
        show_history()
    elif choice == "4":
        show_balance()
    elif choice == "5":
        print("Thank you!")
        break
    else:
        print(" Invalid Choice")    
