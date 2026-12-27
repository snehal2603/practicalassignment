# Task 10: Demonstrate inheritance, method overriding and polymorphism.
class Person:
    def __init__(self, name):
        self.name = name

    def show_role(self):
        print(self.name, "is a person.")


class Student(Person):
    def show_role(self):  # Method overriding
        print(self.name, "is a student.")


class Intern(Person):
    def show_role(self):
        print(self.name, "is an intern.")


people = [Student("Aarav"), Intern("Mira")]
for person in people:  # Same method call, different behavior
    person.show_role()
