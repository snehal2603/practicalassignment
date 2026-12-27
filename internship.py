"""Internship registration module."""
from datetime import date
from storage import load_records, save_records, get_non_empty


class InternshipManager:
    def __init__(self):
        self.registrations = load_records("internships.json")

    def register(self, students):
        print("\n--- Internship Registration ---")
        student_id = get_non_empty("Student ID: ")
        student = students.find(student_id)
        if not student:
            print("Student ID not found. Register the student first.")
            return
        company = get_non_empty("Company name: ")
        role = get_non_empty("Internship role: ")
        duration = get_non_empty("Duration (e.g. 8 weeks): ")
        item = {
            "student_id": student["student_id"],
            "student_name": student["name"],
            "company": company,
            "role": role,
            "duration": duration,
            "registration_date": date.today().isoformat(),
            "status": "Registered"
        }
        self.registrations.append(item)
        save_records("internships.json", self.registrations)
        print("Internship registration saved.")

    def view_registrations(self):
        print("\n--- Internship Registrations ---")
        if not self.registrations:
            print("No internship registrations found.")
            return
        for item in self.registrations:
            print(
                f"{item['student_id']} - {item['student_name']} | "
                f"{item['company']} | {item['role']} | "
                f"{item['duration']} | {item['status']}"
            )
