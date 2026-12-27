# Task 13: Simple menu-driven application using functions and loops.
def add_numbers():
    try:
        first = float(input("First number: "))
        second = float(input("Second number: "))
        print("Sum:", first + second)
    except ValueError:
        print("Please enter valid numbers.")


while True:
    print("\n1. Add two numbers")
    print("2. Display a message")
    print("0. Exit")
    choice = input("Enter choice: ")

    if choice == "1":
        add_numbers()
    elif choice == "2":
        print("Welcome to the Python menu-driven application!")
    elif choice == "0":
        print("Goodbye!")
        break
    else:
        print("Invalid choice.")
