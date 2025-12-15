contacts = {}
def add_contact():
    name = input("Enter name ")
    phone = input("enter phone")
    email = input("ENter email :")
    contacts[name] = {"phone": phone , "email":email}
    print("Contact Added Successfully")
    
def update_contact():
    name = input("Enter name to update:")
    if name in contacts:
        phone = input("Enter new phone:")
        email = input("enter new email:")
        contacts[name]["phone"] = phone
        contacts[name]["email"] = email
        print("Contact updated")
    else:
        print("Contact not Found")
        
def delete_contact():
    name = input("Enter name to delete: ")
    if name in contacts:
        del contacts[name]
        print(" Contact Deleted")
    else:
        print(" Contact Not Found")

def search_contact():
    name = input("Enter name to search: ")
    if name in contacts:
        print("Name:", name)
        print("Phone:", contacts[name]["phone"])
        print("Email:", contacts[name]["email"])
    else:
        print("Contact not found")
        
def display_contacts():
    if not contacts:
        print("No contacts available")
        return
    for name in sorted(contacts):
        print(name, "-", contacts[name]["phone"], "-", contacts[name]["email"])
    
while True:
    print("\n--- CONTACT BOOK MENU ---")
    print("1. Add Contact")
    print("2. Update Contact")
    print("3. Delete Contact")
    print("4. Search Contact")
    print("5. Display All Contacts")
    print("6. Exit")
    
    choice = input("Enter your choice: ")

    if choice == "1":
        add_contact()
    elif choice == "2":
        update_contact()
    elif choice == "3":
        delete_contact()
    elif choice == "4":
        search_contact()
    elif choice == "5":
        display_contacts()
    elif choice == "6":
        print("Thank you!")
        break
    else:
        print(" Invalid Choice")