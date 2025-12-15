users = {
    "user1": {
        "pin": 1234,
        "balance": 10000
    }
}

def atm():
    user_id = "user1"
    entered_pin = int(input("Enter your PIN: "))

    if entered_pin != users[user_id]["pin"]:
        print(" Incorrect PIN")
        return

    while True:
        print("\n--- ATM MENU ---")
        print("1. Balance Inquiry")
        print("2. Deposit Money")
        print("3. Withdraw Money")
        print("4. Exit")

        choice = input("Choose an option: ")

        if choice == "1":
            print("Your Balance is:", users[user_id]["balance"])

        elif choice == "2":
            amount = int(input("Enter deposit amount: "))
            users[user_id]["balance"] += amount
            print(" Amount Deposited Successfully")

        elif choice == "3":
            amount = int(input("Enter withdrawal amount: "))
            if amount <= users[user_id]["balance"]:
                users[user_id]["balance"] -= amount
                print(" Please collect your cash")
            else:
                print(" Insufficient Balance")

        elif choice == "4":
            print("Thank you for using ATM")
            break

        else:
            print(" Invalid Option")

atm()
