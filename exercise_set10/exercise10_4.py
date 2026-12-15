# Exercise 10.4: Countries and Capitals

import json

# Open the JSON file.
file = open("countries.json", "r", encoding="utf-8")

# Read the contents of the file.
json_data = file.read()

# Convert JSON data into Python format.
countries = json.loads(json_data)

# Print each country's name and capital.
for country in countries:
    print(country["country"] + " : " + str(country["capital"]))

# Close the file.
file.close()