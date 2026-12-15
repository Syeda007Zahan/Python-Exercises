
# Exercise 10.6: Excel/CSV
# AI usage: ChatGPT was used to help understand the CSV module,
# file handling, and how to read data into a collection.
# I reviewed the code and used it to practice reading CSV data.

import csv

# Open the CSV file in read mode.
# The file is in the same folder as this Python file.
file = open("serialtest.csv", "r", encoding="utf-8")

# Use csv.reader() to read the CSV file.
# It organizes the file contents into rows.
data = csv.reader(file)

# Print each row of the CSV file using a loop.
# This helps me understand how to access data row by row.
for row in data:
    print(row)

# Close the file after reading to release the file resource.
file.close()
