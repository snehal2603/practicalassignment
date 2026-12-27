# Task 11: Store and retrieve student records using a text file.
filename = "student_records.txt"

with open(filename, "a", encoding="utf-8") as file:
    student_id = input("Student ID: ")
    name = input("Student name: ")
    file.write(student_id + "," + name + "\n")

print("\nSaved student records:")
with open(filename, "r", encoding="utf-8") as file:
    print(file.read())
