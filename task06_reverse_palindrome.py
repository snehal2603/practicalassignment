# Task 6: Reverse a string and check for palindrome.
text = input("Enter a word or text: ")
reversed_text = text[::-1]
print("Reversed text:", reversed_text)

if text.replace(" ", "").lower() == reversed_text.replace(" ", "").lower():
    print("It is a palindrome.")
else:
    print("It is not a palindrome.")
