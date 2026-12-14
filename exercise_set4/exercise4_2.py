
# Exercise 4.2 - Palindrome
# AI usage: I used ChatGPT to understand the palindrome task,
# reverse a string, and organize the program into sections.

# Ask the user to enter some text.
# AI usage: ChatGPT helped me understand how to use input().
text = input("Give some text: ")

# Reverse the given text and save it in a separate variable.
# AI usage: ChatGPT helped me understand string slicing [::-1]
# as a way to reverse the text.
reversed_text = text[::-1]

# Print the reversed text.
# AI usage: ChatGPT helped me follow the output format in the PDF.
print(reversed_text)

# Check whether the text is empty or a palindrome.
# AI usage: ChatGPT helped me structure the if-elif-else conditions.
if text == "":
    print("Your text is empty.")
elif text == reversed_text:
    print("Palindrome: YES")
else:
    print("Palindrome: NO")
