"""Marks, percentage and grade management."""
from storage import load_records, save_records, get_non_empty, get_float


def calculate_percentage(marks, total):
    return (marks / total) * 100


def calculate_grade(percentage):
    if percentage >= 90:
        return "A+"
    elif percentage >= 80:
        return "A"
    elif percentage >= 70:
        return "B"
    elif percentage >= 60:
        return "C"
    elif percentage >= 40:
        return "D"
    return "F"


class PerformanceManager:
    def __init__(self):
        self.records = load_records("marks.json")

    def add_marks(self, students):
        print("\n--- Add / Update Marks ---")
        student_id = get_non_empty("Student ID: ")
        student = students.find(student_id)
        if not student:
            print("Student not found.")
            return
        subject = get_non_empty("Subject: ")
        total = get_float("Maximum marks: ", 1)
        marks = get_float("Marks obtained: ", 0, total)
        percentage = round(calculate_percentage(marks, total), 2)
        grade = calculate_grade(percentage)

        for record in self.records:
            if record["student_id"] == student["student_id"] and record["subject"].lower() == subject.lower():
                record.update({"marks": marks, "total": total,
                               "percentage": percentage, "grade": grade})
                save_records("marks.json", self.records)
                print("Marks updated.")
                return

        self.records.append({
            "student_id": student["student_id"],
            "student_name": student["name"],
            "subject": subject,
            "marks": marks,
            "total": total,
            "percentage": percentage,
            "grade": grade
        })
        save_records("marks.json", self.records)
        print(f"Marks saved. Percentage: {percentage}% | Grade: {grade}")

    def view_performance(self, students):
        student_id = get_non_empty("Enter Student ID: ")
        matches = [
            record for record in self.records
            if record["student_id"].lower() == student_id.lower()
        ]
        if not matches:
            print("No performance records found.")
            return
        print("\n--- Performance Report ---")
        for record in matches:
            print(f"{record['subject']}: {record['marks']}/{record['total']} | "
                  f"{record['percentage']}% | Grade {record['grade']}")
