
points = int(input("Exam points:\n"))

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
