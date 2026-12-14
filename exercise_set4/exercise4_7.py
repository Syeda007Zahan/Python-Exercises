
# Advanced Exercise 4.7 - Number to Words
# AI usage: I used ChatGPT to understand how to convert
# numeric digits into words using string replacement.

# Ask the user to enter a number.
# AI usage: ChatGPT helped me understand why input()
# stores the entered number as a string.
number = input("Enter a number (maximum 5 digits): ")

# Check that the input contains no more than five digits.
# AI usage: ChatGPT helped me use len() to check the input length.
if len(number) > 5:
    print("Please enter a maximum of 5 digits.")

else:
    # Replace each digit with its corresponding word.
    # AI usage: ChatGPT helped me understand how replace()
    # can convert digits into words without using a loop.
    number = number.replace("0", "zero")
    number = number.replace("1", "one")
    number = number.replace("2", "two")
    number = number.replace("3", "three")
    number = number.replace("4", "four")
    number = number.replace("5", "five")
    number = number.replace("6", "six")
    number = number.replace("7", "seven")
    number = number.replace("8", "eight")
    number = number.replace("9", "nine")

    # Display the converted number.
    # AI usage: ChatGPT helped me format the final output.
    # AI usage: ChatGPT helped me add spaces between the number words.
    print(number.replace("one", "one ").replace("two", "two ").replace("three", "three ").replace("four",
                                                                                                  "four ").replace(
        "five", "five ").replace("six", "six ").replace("seven", "seven ").replace("eight", "eight ").replace("nine",
                                                                                                              "nine ").replace(
        "zero", "zero ").strip())
