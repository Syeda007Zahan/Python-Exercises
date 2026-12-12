# Exercise 7.8 - Average Queue Time in Oulu
# AI usage: ChatGPT helped me understand and structure the code.

import json
import urllib.request

# Download the queue-time data
url = "https://api.ouka.fi/v1/chc_waiting_times_monthly_stats?order=year.desc,month.desc"

req = urllib.request.Request(
    url,
    headers={"User-Agent": "Mozilla/5.0"}
)

raw_data = urllib.request.urlopen(req).read().decode("UTF-8")
queue_data = json.loads(raw_data)

# Ask the user for a year
selected_year = input("Give a year between 2017 and 2021: ")

# Initialize variables
total_queue_time = 0
count = 0

# Calculate the average queue time for the selected year
for record in queue_data:

    # Ignore records with a missing timestamp
    if record["timestamp"] is not None:

        # Check if the record belongs to the selected year
        if str(record["year"]) == selected_year:

            # Calculate the average of doctor and nurse queue times
            doctor_queue = float(record["doctor_queue"])
            nurse_queue = float(record["nurse_queue"])

            average_queue = (doctor_queue + nurse_queue) / 2

            # Add the queue time to the total
            total_queue_time += average_queue
            count += 1

# Print the result
if count > 0:
    average = total_queue_time / count
    print(f"Average queue time in Oulu in {selected_year}: {average:.2f}")
else:
    print("No data found for the selected year.")