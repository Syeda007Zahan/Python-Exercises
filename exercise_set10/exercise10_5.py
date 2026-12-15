
# Exercise 10.5: Maintenance Report

import json
from datetime import date

# Check if the maintenance report file already exists.
try:
    file = open("maintenance.json", "r", encoding="utf-8")
    report = json.load(file)
    file.close()

    print("Latest maintenance report...")
    print("Date:", report["date"])
    print("By:", report["name"])
    print("Situation code:", report["code"])
    print("Message:", report["description"])

except FileNotFoundError:
    print("No previous maintenance report found.")

# Ask the user for maintenance information.
name = input("Name of the maintenance person: ")
code = input("Situation code: ")
description = input("Description: ")

# Add the current date.
current_date = date.today().strftime("%d.%m.%Y")

# Create a dictionary with the information.
report = {
    "date": current_date,
    "name": name,
    "code": code,
    "description": description
}

# Save the information into a JSON file.
file = open("maintenance.json", "w", encoding="utf-8")
json.dump(report, file, indent=4)
file.close()
