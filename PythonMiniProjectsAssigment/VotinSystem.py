candidates = {}
voters = set()

def add_candidate():
    name = input("Enter candidate name: ")
    if name in candidates:
        print("Candidate already exists")
    else:
        candidates[name] = 0
        print(" Candidate added")

def cast_vote():
    voter = input("Enter voter name: ")
    if voter in voters:
        print(" You have already voted")
        return

    print("Candidates:")
    for c in candidates:
        print("-", c)

    choice = input("Vote for candidate: ")

    if choice in candidates:
        candidates[choice] += 1
        voters.add(voter)
        print(" Vote cast successfully")
    else:
        print(" Invalid candidate")

def show_result():
    if not candidates:
        print("No candidates available")
        return

    print("\n--- VOTING RESULTS ---")
    for name, votes in candidates.items():
        print(name, ":", votes)

    winner = max(candidates, key=candidates.get)
    print(" Winner:", winner)

while True:
    print("\n--- VOTING MENU ---")
    print("1. Add Candidate")
    print("2. Cast Vote")
    print("3. Show Result")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_candidate()
    elif choice == "2":
        cast_vote()
    elif choice == "3":
        show_result()
    elif choice == "4":
        print("Thank you!")
        break
    else:
        print(" Invalid Choice")
