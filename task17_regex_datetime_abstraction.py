# Extra examples: regular expressions, date/time and abstraction.
import re
from datetime import date, datetime
from abc import ABC, abstractmethod


email = input("Enter email address: ")
if re.fullmatch(r"[^@\s]+@[^@\s]+\.[^@\s]+", email):
    print("Email format looks valid.")
else:
    print("Invalid email format.")

print("Today's date:", date.today())
print("Current date and time:", datetime.now().strftime("%Y-%m-%d %H:%M:%S"))


class Report(ABC):
    @abstractmethod
    def create(self):
        pass


class StudentReport(Report):
    def create(self):
        print("Student report created.")


report = StudentReport()
report.create()
