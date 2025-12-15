address_book = []

def add_contact():
    name = input("Enter name: ")
    phone = input("Enter phone number: ")
    email = input("Enter email: ")

    contact = (name, phone, email)
    address_book.append(contact)
    print(" Contact added successfully")

def search_contact():
    search_name = input("Enter name to search: ")

    for contact in address_book:
        if contact[0].lower() == search_name.lower():
            print("Name:", contact[0])
            print("Phone:", contact[1])
            print("Email:", contact[2])
            return

    print(" Contact not found")

def show_contacts():
    if not address_book:
        print("No contacts available")
        return

    print("\n--- ADDRESS BOOK ---")
    for c in address_book:
        print("Name:", c[0], "| Phone:", c[1], "| Email:", c[2])

while True:
    print("\n--- ADDRESS BOOK MENU ---")
    print("1. Add Contact")
    print("2. Search Contact")
    print("3. Show All Contacts")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_contact()
    elif choice == "2":
        search_contact()
    elif choice == "3":
        show_contacts()
    elif choice == "4":
        print("Thank you!")
        break
    else:
        print(" Invalid choice")
