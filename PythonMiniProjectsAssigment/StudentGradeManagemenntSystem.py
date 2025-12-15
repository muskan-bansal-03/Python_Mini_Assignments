student_grades={}

while True:
    print("\n--- Student Grade Manager ---")
    print("1. Add/Update Student Grades")
    print("2. View Student Grades")
    print("3. View all Grades")
    print("4. Exit")

    choice = input("Enter your choice: ")
    if choice == "1":
        name = input("Enter student name: ")
        grade = input("Enter student grade: ")
        student_grades[name] = grade
        print(f"Grade for {name} added/updated.")

    elif choice == "2":
        name = input("Enter student name: ")
        grade = student_grades.get(name)
        if grade is None:
            print("Student doesn't exist.")
        else:
            print(f"{name}'s Grade: {grade}")

    elif choice == "3":
        if not student_grades:
            print("No grades entered yet")
        else:
            print("\n--- All Grades ---")
            for student, grade in student_grades.items():
                print(f"{student}: {grade}")

    elif choice == "4":
        print("Goodbye")
        break
    else:
        print("Invalid choice.")