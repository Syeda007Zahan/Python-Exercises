# Exercise 3.6 - Leap Year
# AI usage: ChatGPT helped me understand the leap year conditions.

# Ask the user to enter a year
year = int(input("Enter the year: "))

# Check whether the year is a leap year
if year % 400 == 0:
    print("Leap year: YES")
elif year % 100 == 0:
    print("Leap year: NO")
elif year % 4 == 0:
    print("Leap year: YES")
else:
    print("Leap year: NO")