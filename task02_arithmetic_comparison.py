# Task 2: Arithmetic and comparison operations.
a = float(input("Enter first number: "))
b = float(input("Enter second number: "))

print("Addition:", a + b)
print("Subtraction:", a - b)
print("Multiplication:", a * b)
if b != 0:
    print("Division:", a / b)
else:
    print("Division is not possible by zero.")

print("a is greater than b:", a > b)
print("a is equal to b:", a == b)
print("a is less than b:", a < b)
