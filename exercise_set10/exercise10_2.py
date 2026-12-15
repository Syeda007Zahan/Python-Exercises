
# Exercise 10.2: Guestbook

# Ask the user whether they want to read or write.
choice = input("Would you like to read or write into the guestbook? (r/w): ")

# Read messages from the guestbook.
if choice == "r":
    file = open("guestbook.txt", "r", encoding="utf-8")

    for line in file:
        print(line.strip())

    file.close()

# Write a new message into the guestbook.
elif choice == "w":
    message = input("Write a new message: ")

    file = open("guestbook.txt", "a", encoding="utf-8")
    file.write(message + "\n")
    file.close()
