
# Exercise 4.3 - Text Operations
# AI usage: I used ChatGPT to understand the string operations
# and organize the exercise into five phases.

# Phase 1: Print the original text and replace "fox" with "duck".
# AI usage: ChatGPT helped me understand the replace() method
# and how to modify the same text variable.
text = "The quick brown fox jumps over the lazy dog. That " \
       "sentence contains every letter in the English alphabet. Neat!"

print(text)

text = text.replace("fox", "duck")
print(text)

# Phase 2: Ask the user for a word to remove from the text.
# AI usage: ChatGPT helped me use an if-statement to check
# whether the word exists before removing it.
word = input("Which word should be removed? ")

if word in text:
    text = text.replace(word, "")
    print(text)
else:
    print("Word not found.")

# Phase 3: Print the number of characters in the text.
# AI usage: ChatGPT helped me understand how len() counts characters.
print(f"{len(text)} characters.")

# Phase 4: Replace periods with newline characters.
# AI usage: ChatGPT helped me understand how to use replace()
# to change periods into line breaks.
text = text.replace(".", "\n")
print(text)

# Phase 5: Ask the user for a new sentence.
# AI usage: ChatGPT helped me understand how to use input()
# and check the length of the user's sentence.
usertext = input("Write a new sentence: ")

# If the sentence is longer than 20 characters, shorten it.
# AI usage: ChatGPT helped me understand string slicing
# and how to add three dots at the end.
if len(usertext) > 20:
    usertext = usertext[:20] + "..."

# Print the final sentence.
# AI usage: ChatGPT helped me follow the required output format.
print(usertext)
