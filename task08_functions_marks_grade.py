# Task 8: Functions to calculate marks, percentage and grade.
def calculate_percentage(marks, total=100):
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


marks = float(input("Enter marks obtained: "))
total = float(input("Enter maximum marks: "))
if total <= 0 or marks < 0 or marks > total:
    print("Please enter valid marks.")
else:
    percentage = calculate_percentage(marks, total)
    print("Percentage:", round(percentage, 2))
    print("Grade:", calculate_grade(percentage))
