students = {}

def add_student():
    sid = input("Enter Student ID: ")
    name = input("Enter Student Name: ")
    age = input("Enter Age: ")
    course = input("Enter Course: ")

    students[sid] = {
        "Name": name,
        "Age": age,
        "Course": course
    }
    print("Student added successfully!")

def view_students():
    if not students:
        print("No student records found.")
    else:
        for sid, details in students.items():
            print("\nStudent ID:", sid)
            print("Name:", details["Name"])
            print("Age:", details["Age"])
            print("Course:", details["Course"])

def search_student():
    sid = input("Enter Student ID to search: ")
    if sid in students:
        print(students[sid])
    else:
        print("Student not found.")

def delete_student():
    sid = input("Enter Student ID to delete: ")
    if sid in students:
        del students[sid]
        print("Student deleted successfully!")
    else:
        print("Student not found.")

while True:
    print("\n--- STUDENT RECORD MANAGEMENT ---")
    print("1. Add Student")
    print("2. View Students")
    print("3. Search Students")
    print("4. Delete Student")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_student()
    elif choice == "2":
        view_students()
    elif choice == "3":
        search_student()
    elif choice == "4":
        delete_student()
    elif choice == "5":
        print("Thank you!")
        break
    else:
        print("Invalid choice!")
