students = []  # List to store student information
print("Collage management system!")


def menu():
    print("1. Register student")
    print("2. View students")
    print("3. Update student")
    print("4. Delete student")
    print("5. Exit the program")


def register_student():
    print("=====================")
    print("Student Registration")
    print("=====================")
    student_id = input("Enter student ID: ")
    name = input("Enter student name: ")
    phone = input("Enter student phone number: ")
    course = input("Enter student course: ")
    shift = input("Enter student shift: ")
    student = {
        "id": student_id,
        "name": name,
        "phone": phone,
        "course": course,
        "shift": shift
    }
    students.append(student)
    print("Student registered successfully!")


def view_students():
    print("=====================")
    print("All Students")
    print("=====================")
    for student in students:
        print(
            f"ID: {student['id']}, Name: {student['name']}, Phone: {student['phone']}, Course: {student['course']}, Shift: {student['shift']}")
        print("===================")


def update_student():
    print("=====================")
    print("Update Students")
    print("=====================")
    student_id = input("Enter student ID to update: ")
    for student in students:
        if student["id"] == student_id:
            print("Leave blank fields you don't want to update:")
            new_name = input("Enter new student name: ")
            new_phone = input("Enter new student phone number: ")
            new_course = input("Enter new student course: ")
            new_shift = input("Enter new student shift: ")
            if new_name != "":
                student["name"] = new_name
            if new_phone != "":
                student["phone"] = new_phone
            if new_course != "":
                student["course"] = new_course
            if new_shift != "":
                student["shift"] = new_shift
            print("Student updated successfully!")
            return


def delete_student():
    print("=====================")
    print("Delete Students")
    print("=====================")
    student_id = input("Enter student ID to delete: ")
    for student in students:
        if student["id"] == student_id:
            students.remove(student)
            print("Student deleted successfully!")
            return


while True:
    menu()
    choice = input("Enter your choice 1-5: ")
    if choice == "1":
        register_student()
    elif choice == "2":
        view_students()
    elif choice == "3":
        update_student()
    elif choice == "4":
        delete_student()
    elif choice == "5":
        print("the program Exited. Goodbye!")
        break
    else:
        print("You can only enter 1-5. Please try again.")
