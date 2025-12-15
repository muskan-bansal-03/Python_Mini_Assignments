rows = 5
cols = 5

seats = [["O" for _ in range(cols)] for _ in range(rows)]

def show_seats():
    print("\n--- SEAT LAYOUT ---")
    for i in range(rows):
        for j in range(cols):
            print(seats[i][j], end=" ")
        print()

def seat_price(row):
    if row < 2:
        return 200
    else:
        return 120

def book_seat():
    show_seats()
    r = int(input("Enter row number (0-4): "))
    c = int(input("Enter column number (0-4): "))

    if seats[r][c] == "X":
        print(" Seat already booked")
    else:
        seats[r][c] = "X"
        price = seat_price(r)
        print(" Seat booked successfully")
        print("Ticket Price: ₹", price)

while True:
    print("\n--- MOVIE TICKET MENU ---")
    print("1. Show Seats")
    print("2. Book Seat")
    print("3. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        show_seats()
    elif choice == "2":
        book_seat()
    elif choice == "3":
        print("Enjoy the movie ")
        break
    else:
        print(" Invalid choice")
