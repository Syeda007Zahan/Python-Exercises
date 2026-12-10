# Exercise 3.5 - Exam Grade
# AI usage: ChatGPT helped me understand the grading conditions
# and structure the if-elif statements.

# Ask the user for exam points
points = int(input("Exam points: "))

# Check if the points are valid and determine the grade
if points < 0 or points > 100:
    print("Invalid points value.")
elif points <= 50:
    print("Grade: 0")
elif points <= 60:
    print("Grade: 1")
elif points <= 70:
    print("Grade: 2")
elif points <= 80:
    print("Grade: 3")
elif points <= 90:
    print("Grade: 4")
else:
    print("Grade: 5")