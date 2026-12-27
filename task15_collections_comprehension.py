# Extra examples: tuple, set, dictionary and comprehensions.
student_names = ["Aarav", "Mira", "Aarav", "Riya"]
name_tuple = tuple(student_names)
unique_names = set(student_names)
name_lengths = {name: len(name) for name in unique_names}
long_names = [name for name in unique_names if len(name) > 4]

print("Tuple:", name_tuple)
print("Set (unique names):", unique_names)
print("Dictionary (name lengths):", name_lengths)
print("Names longer than four letters:", long_names)
