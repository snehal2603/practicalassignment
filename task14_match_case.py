# Extra example: match-case (Python 3.10+).
choice = input("Enter 1, 2 or 3: ")

match choice:
    case "1":
        print("You selected Student Registration.")
    case "2":
        print("You selected Attendance.")
    case "3":
        print("You selected Performance.")
    case _:
        print("Invalid choice.")
