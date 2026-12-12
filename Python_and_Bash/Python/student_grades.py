# Student Grades

students = {
    "Rahul": "A",
    "Priya": "B",
    "Arun": "C"
}

while True:
    print("\n1. Add student")
    print("2. Update grade")
    print("3. Show all grades")
    print("4. Exit")

    choice = input("Choose an option: ")

    if choice == "1":
        name = input("Student name: ")
        grade = input("Grade: ")
        students[name] = grade
        print("Student added.")

    elif choice == "2":
        name = input("Student name to update: ")
        if name in students:
            students[name] = input("New grade: ")
            print("Grade updated.")
        else:
            print("Student not found.")

    elif choice == "3":
        if students:
            for name, grade in students.items():
                print(name, ":", grade)
        else:
            print("No student records.")

    elif choice == "4":
        print("Exiting.")
        break

    else:
        print("Invalid option. Try again.")
