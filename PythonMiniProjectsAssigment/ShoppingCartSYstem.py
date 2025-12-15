items = {
    "Apple": 50,
    "Banana": 20,
    "Milk": 30,
    "Bread": 40
}

cart = []

while True:
    print("\n--- SHOPPING MENU ---")
    print("1. View Items")
    print("2. Add Item to Cart")
    print("3. Remove Item from Cart")
    print("4. View Bill")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        print("\nAvailable Items:")
        for item, price in items.items():
            print(item, ":", price)

    elif choice == "2":
        item = input("Enter item name to add: ")
        if item in items:
            cart.append(item)
            print(" Item added to cart")
        else:
            print(" Item not available")

    elif choice == "3":
        item = input("Enter item name to remove: ")
        if item in cart:
            cart.remove(item)
            print(" Item removed from cart")
        else:
            print(" Item not in cart")

    elif choice == "4":
        total = 0
        for item in cart:
            total += items[item]

        print("Total Bill:", total)

        if total > 500:
            total -= total * 0.10
            print("Discount Applied: 10%")

        print("Payable Amount:", total)

    elif choice == "5":
        print("Thank you for shopping!")
        break

    else:
        print(" Invalid Choice")
