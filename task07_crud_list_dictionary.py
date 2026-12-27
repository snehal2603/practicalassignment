# Task 7: Basic CRUD operations using a list of dictionaries.
students = []

while True:
    print("\n1. Add  2. View  3. Update  4. Delete  0. Exit")
    choice = input("Choice: ").strip()

    if choice == "1":
        student_id = input("Student ID: ").strip()
        if any(s["id"] == student_id for s in students):
            print("ID already exists.")
            continue
        name = input("Name: ").strip()
        students.append({"id": student_id, "name": name})
        print("Student added.")
    elif choice == "2":
        for student in students:
            print(student)
        if not students:
            print("No records.")
    elif choice == "3":
        student_id = input("ID to update: ").strip()
        for student in students:
            if student["id"] == student_id:
                student["name"] = input("New name: ").strip()
                print("Updated.")
                break
        else:
            print("Student not found.")
    elif choice == "4":
        student_id = input("ID to delete: ").strip()
        for student in students:
            if student["id"] == student_id:
                students.remove(student)
                print("Deleted.")
                break
        else:
            print("Student not found.")
    elif choice == "0":
        break
    else:
        print("Invalid choice.")
