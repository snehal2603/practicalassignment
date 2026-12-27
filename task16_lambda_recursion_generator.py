# Extra examples: lambda, recursion, iterator and generator.
square = lambda number: number * number
print("Square:", square(5))


def factorial(number):
    if number <= 1:
        return 1
    return number * factorial(number - 1)


print("Factorial:", factorial(5))


def student_id_generator():
    for number in range(1, 4):
        yield f"S{number:03d}"


ids = student_id_generator()
for student_id in ids:
    print("Generated ID:", student_id)
