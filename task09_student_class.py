# Task 9: Student class with attributes and methods.
class Student:
    college = "ABC College"  # Class variable

    def __init__(self, student_id, name, course):
        self.student_id = student_id  # Instance variables
        self.name = name
        self.course = course

    def display(self):
        print("ID:", self.student_id)
        print("Name:", self.name)
        print("Course:", self.course)
        print("College:", Student.college)


student = Student("S101", "Aarav", "Computer Engineering")
student.display()
