# Exercise 10.3: Random Proverb

import random

# Open the file and read the proverbs.
file = open("wisewords.txt", "r", encoding="utf-8")

# Read the contents and convert them into a list.
proverbs = file.readlines()

# Remove extra newline characters.
proverbs = [proverb.strip() for proverb in proverbs]

# Calculate a random index.
random_index = random.randint(0, len(proverbs) - 1)

# Print a random proverb.
print(proverbs[random_index])

# Close the file.
file.close()