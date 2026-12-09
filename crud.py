students = ["ram","dev","rithik"]

while True:
    print("1. Add Students")
    print("2. view Students")
    print("3. update students")
    print("4. delete students")
    print("5. exit students")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        name = input("Enter student name: ")
        students.append(name)
        print("Student added successfully")

    elif choice == 2:
        print("Student list:")
        for student in students:
            print(student)

    elif choice == 3:
        old_name = input("Enter student name to update: ")
        if old_name in students:
            new_name = input("Enter new name: ")
            index = students.index(old_name)
            students[index] = new_name
            print("Student updated successfully")
        else:
            print("Student not found")

    elif choice == 4:
        name = input("Enter student name to delete: ")
        if name in students:
            students.remove(name)
            print("Student deleted successfully")
        else:
            print("Student not found")

    elif choice == 5:
        print("Thank You!")
        break

    else:
        print("Invalid choice")
