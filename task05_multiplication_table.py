# Task 5: Generate a multiplication table using a loop.
number = int(input("Enter a number: "))
for i in range(1, 11):
    print(number, "x", i, "=", number * i)
