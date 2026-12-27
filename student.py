"""Student registration and CRUD operations."""
import re
from storage import load_records, save_records, get_non_empty, get_int
from datetime import date


class Person:
    """Parent class used to demonstrate inheritance."""
    def __init__(self, name, email):
        self.name = name
        self.email = email


class Student(Person):
    """Student model; private ID demonstrates encapsulation."""
    institution = "Student & Internship Management System"

    def __init__(self, student_id, name, email, phone, course, year):
        super().__init__(name, email)
        self.__student_id = student_id
        self.phone = phone
        self.course = course
        self.year = year

    @property
    def student_id(self):
        return self.__student_id

    def to_dict(self):
        return {
            "student_id": self.student_id,
            "name": self.name,
            "email": self.email,
            "phone": self.phone,
            "course": self.course,
            "year": self.year,
            "created_on": date.today().isoformat()
        }

    def display(self):
        print(f"ID: {self.student_id} | Name: {self.name} | Email: {self.email}")
        print(f"Phone: {self.phone} | Course: {self.course} | Year: {self.year}")


class StudentManager:
    def __init__(self):
        self.students = load_records("students.json")

    def save(self):
        save_records("students.json", self.students)

    def find(self, student_id):
        for student in self.students:
            if student["student_id"].lower() == student_id.lower():
                return student
        return None

    def add_student(self):
        print("\n--- Student Registration ---")
        student_id = get_non_empty("Student ID: ")
        if self.find(student_id):
            print("That student ID already exists.")
            return

        name = get_non_empty("Full name: ")
        email = get_non_empty("Email: ")
        if not re.fullmatch(r"[^@\s]+@[^@\s]+\.[^@\s]+", email):
            print("Invalid email format. Student was not registered.")
            return
        phone = get_non_empty("Phone number: ")
        course = get_non_empty("Course / Department: ")
        year = get_int("Year of study (1-5): ", 1, 5)

        student = Student(student_id, name, email, phone, course, year)
        self.students.append(student.to_dict())
        self.save()
        print("Student registered successfully.")

    def view_students(self):
        print("\n--- Student Records ---")
        if not self.students:
            print("No student records found.")
            return
        for student in self.students:
            print("-" * 45)
            print(f"ID: {student['student_id']}")
            print(f"Name: {student['name']}")
            print(f"Email: {student['email']}")
            print(f"Phone: {student['phone']}")
            print(f"Course: {student['course']}")
            print(f"Year: {student['year']}")

    def search_student(self):
        student_id = get_non_empty("Enter Student ID to search: ")
        student = self.find(student_id)
        if student:
            print("\nStudent found:")
            for key, value in student.items():
                print(f"{key.replace('_', ' ').title()}: {value}")
        else:
            print("Student not found.")

    def update_student(self):
        student_id = get_non_empty("Enter Student ID to update: ")
        student = self.find(student_id)
        if not student:
            print("Student not found.")
            return
        print("Press Enter to keep the existing value.")
        for field in ("name", "email", "phone", "course"):
            new_value = input(f"{field.title()} [{student[field]}]: ").strip()
            if new_value:
                if field == "email" and not re.fullmatch(r"[^@\s]+@[^@\s]+\.[^@\s]+", new_value):
                    print("Invalid email. Existing email kept.")
                else:
                    student[field] = new_value
        year = input(f"Year [{student['year']}]: ").strip()
        if year:
            try:
                year_number = int(year)
                if 1 <= year_number <= 5:
                    student["year"] = year_number
                else:
                    print("Year must be between 1 and 5. Existing year kept.")
            except ValueError:
                print("Invalid year. Existing year kept.")
        self.save()
        print("Student details updated.")

    def delete_student(self):
        student_id = get_non_empty("Enter Student ID to delete: ")
        student = self.find(student_id)
        if not student:
            print("Student not found.")
            return
        confirm = input(f"Delete {student['name']}? (y/n): ").strip().lower()
        if confirm == "y":
            self.students.remove(student)
            self.save()
            print("Student deleted.")
        else:
            print("Delete cancelled.")
