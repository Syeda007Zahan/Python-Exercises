# Exercise 6.3 - Exam Grade Statistics
# AI usage: ChatGPT helped me understand and structure the code.

# Ask how many students' grades will be entered
students = int(input("How many students? "))

# Initialize the total grade
total = 0

# Ask for each student's exam grade
for count in range(students):

    # Get the exam grade and convert it to an integer
    grade = int(input("Give exam grade: "))

    # Add the grade to the total
    total += grade

# Calculate the average grade
average = total / students

# Print the average
print(f"Average: {average}")

# Print a description based on the average
if average < 1:
    print("Bad result")
elif average < 2:
    print("Weak result")
elif average < 3:
    print("Average result")
elif average < 4:
    print("Good result")
else:
    print("Excellent result")