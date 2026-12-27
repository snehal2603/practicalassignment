# Task 12: Handle invalid user input.
try:
    age = int(input("Enter your age: "))
except ValueError:
    print("Invalid input. Please enter a whole number.")
else:
    print("Your age is:", age)
finally:
    print("Input program completed.")
