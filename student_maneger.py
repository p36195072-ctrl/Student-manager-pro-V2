import json


try:
    with open("students.json", "r") as file:
        students = json.load(file)
except FileNotFoundError:
    students = {}


def save_data():
    with open("students.json", "w") as file:
        json.dump(students, file, indent=4)


def add_student():
    name = input("Enter name: ").strip()

    if name == "":
        print("Name can't be empty")
        return

    if name in students:
        print("Student already exists")
        return

    age = input("Enter age: ").strip()
    city = input("Enter city: ").strip()

    try:
        student_class = int(input("Enter class: "))

        students[name] = {
            "age": age,
            "city": city,
            "class": student_class
        }

        save_data()
        print("Student Added Successfully!")

    except ValueError:
        print("Class must be a number")


def search_student():
    name = input("Search student: ").strip()

    if name in students:
        print("\nStudent Found")
        print("Name :", name)
        print("Age  :", students[name]["age"])
        print("City :", students[name]["city"])
        print("Class:", students[name]["class"])
    else:
        print("Student Not Found")


def view_all_student():
    if len(students) == 0:
        print("No students found")
        return

    print("\n===== ALL STUDENTS =====")

    for name, details in students.items():
        print(f"""
Name : {name}
Age  : {details['age']}
City : {details['city']}
Class: {details['class']}
-------------------------
""")


def deletestudent():
    name = input("Enter student name to delete: ").strip()

    if name in students:
        confirm = input("Are you sure? (yes/no): ")

        if confirm.lower() == "yes":
            del students[name]
            save_data()
            print("Deleted Successfully")
        else:
            print("Delete Cancelled")
    else:
        print("Student Not Found")


def edit_task():
    name = input("Enter student name to edit: ").strip()

    if name in students:
        age = input("Enter new age: ").strip()
        city = input("Enter new city: ").strip()

        try:
            student_class = int(input("Enter new class: "))

            students[name]["age"] = age
            students[name]["city"] = city
            students[name]["class"] = student_class

            save_data()
            print("Student Updated Successfully")

        except ValueError:
            print("Class must be a number")

    else:
        print("Student Not Found")


def view_one_student():
    name = input("Enter student name: ").strip()

    if name in students:
        print("\n===== STUDENT DETAILS =====")
        print("Name :", name)
        print("Age  :", students[name]["age"])
        print("City :", students[name]["city"])
        print("Class:", students[name]["class"])
    else:
        print("Student Not Found")


# Main Menu
while True:

    print("\n===== STUDENT MANAGER =====")
    print("1. Add Student")
    print("2. Search Student")
    print("3. View All Students")
    print("4. Delete Student")
    print("5. Edit Student")
    print("6. View One Student")
    print("7. Exit")

    print("Total Students:", len(students))

    choice = input("Enter choice: ").strip()

    if choice == "1":
        add_student()

    elif choice == "2":
        search_student()

    elif choice == "3":
        view_all_student()

    elif choice == "4":
        deletestudent()

    elif choice == "5":
        edit_task()

    elif choice == "6":
        view_one_student()

    elif choice == "7":
        print("Data saved successfully!")
        print("Exiting...")
        break

    else:
        print("Invalid Choice! Please try again.")