students = {}

while True:
    print("\n1. Add Student")
    print("2. View Student")
    print("3. View All Students")
    print("4. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        roll = input("Enter Roll Number: ")
        name = input("Enter Name: ")

        students[roll] = name
        print("Student Added Successfully")

    elif choice == "2":
        roll = input("Enter Roll Number: ")

        if roll in students:
            print("Name:", students[roll])
        else:
            print("Student Not Found")

    elif choice == "3":
        if len(students) == 0:
            print("No Student Records Found")

        else:
            print("\nAll Student Records:")

            for roll, name in students.items():
                print("Roll No:", roll, "| Name:", name)

    elif choice == "4":
        print("Exiting...")
        break

    else:
        print("Invalid Choice")