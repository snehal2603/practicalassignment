"""Main CLI application for Student & Internship Management System."""
from student import StudentManager
from internship import InternshipManager
from attendance import AttendanceManager
from performance import PerformanceManager


def show_menu():
    print("\n" + "=" * 55)
    print("       STUDENT & INTERNSHIP MANAGEMENT SYSTEM")
    print("=" * 55)
    print("1. Register Student")
    print("2. View All Students")
    print("3. Update Student")
    print("4. Delete Student")
    print("5. Register for Internship")
    print("6. View Internship Registrations")
    print("7. Mark Attendance")
    print("8. View Attendance")
    print("9. Add / Update Marks")
    print("10. View Student Performance")
    print("11. Search Student by ID")
    print("0. Exit")
    print("=" * 55)


def main():
    students = StudentManager()
    internships = InternshipManager()
    attendance = AttendanceManager()
    performance = PerformanceManager()

    while True:
        show_menu()
        choice = input("Enter your choice: ").strip()

        if choice == "1":
            students.add_student()
        elif choice == "2":
            students.view_students()
        elif choice == "3":
            students.update_student()
        elif choice == "4":
            students.delete_student()
        elif choice == "5":
            internships.register(students)
        elif choice == "6":
            internships.view_registrations()
        elif choice == "7":
            attendance.mark_attendance(students)
        elif choice == "8":
            attendance.view_attendance(students)
        elif choice == "9":
            performance.add_marks(students)
        elif choice == "10":
            performance.view_performance(students)
        elif choice == "11":
            students.search_student()
        elif choice == "0":
            print("Thank you for using the system. Goodbye!")
            break
        else:
            print("Invalid choice. Please enter a number from the menu.")


if __name__ == "__main__":
    main()
