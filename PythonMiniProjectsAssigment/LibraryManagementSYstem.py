library ={}

def add_book():
    book = input("Enter book name")
    if book in library:
        print("Book Already exists")
    else:
        library[book] = 'Available'
        print("Book added successfully")
        
def issue_book():
    book = input("Enter book name to issue:")
    if book in library :
        if library[book] == 'Available':
            library[book] = "Issued"
            print("Book Issued")
        else:
            print("Book already issued")
    else:
        print("Book not found")
        
def return_book():
    book = input("Enter book name to return: ")
    if book in library:
        if library[book] == "Issued":
            library[book] = "Available"
            print("Book returned")
        else:
            print("Book was not issued")
    else:
        print(" Book not found")

def search_book():
    book = input("Enter book name to search: ")
    if book in library:
        print("Book:", book)
        print("Status:", library[book])
    else:
        print(" Book not found")
def display_books():
    if not library:
        print("Library is empty")
    else:
        for book, status in library.items():
            print(book, "-", status)

while True:
    print("\n--- LIBRARY MENU ---")
    print("1. Add Book")
    print("2. Issue Book")
    print("3. Return Book")
    print("4. Search Book")
    print("5. Display All Books")
    print("6. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_book()
    elif choice == "2":
        issue_book()
    elif choice == "3":
        return_book()
    elif choice == "4":
        search_book()
    elif choice == "5":
        display_books()
    elif choice == "6":
        print("Thank you!")
        break
    else:
        print(" Invalid Choice")