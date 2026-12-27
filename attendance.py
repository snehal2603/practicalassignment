"""Attendance recording and reporting."""
from datetime import date
from storage import load_records, save_records, get_non_empty


class AttendanceManager:
    def __init__(self):
        self.records = load_records("attendance.json")

    def mark_attendance(self, students):
        print("\n--- Mark Attendance ---")
        student_id = get_non_empty("Student ID: ")
        student = students.find(student_id)
        if not student:
            print("Student not found.")
            return
        attendance_date = input("Date (YYYY-MM-DD, Enter for today): ").strip()
        if not attendance_date:
            attendance_date = date.today().isoformat()
        try:
            date.fromisoformat(attendance_date)
        except ValueError:
            print("Invalid date. Use YYYY-MM-DD.")
            return

        status = input("Status (P = Present, A = Absent): ").strip().upper()
        if status not in ("P", "A"):
            print("Invalid status.")
            return

        # One attendance entry per student per date; update if it already exists.
        for record in self.records:
            if record["student_id"] == student["student_id"] and record["date"] == attendance_date:
                record["status"] = status
                save_records("attendance.json", self.records)
                print("Existing attendance updated.")
                return

        self.records.append({
            "student_id": student["student_id"],
            "student_name": student["name"],
            "date": attendance_date,
            "status": status
        })
        save_records("attendance.json", self.records)
        print("Attendance saved.")

    def view_attendance(self, students):
        student_id = input("Student ID (Enter for all students): ").strip()
        matches = [
            record for record in self.records
            if not student_id or record["student_id"].lower() == student_id.lower()
        ]
        if not matches:
            print("No attendance records found.")
            return
        for record in matches:
            print(f"{record['date']} | {record['student_id']} | "
                  f"{record['student_name']} | "
                  f"{'Present' if record['status'] == 'P' else 'Absent'}")
