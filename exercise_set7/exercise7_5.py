# Exercise 7.5 - Weather Data
# AI usage: ChatGPT helped me understand and structure the code.

import json
import urllib.request

# Download weather data from the API
url = "https://edu.frostbit.fi/api/weather/"
req = urllib.request.Request(url)
raw_data = urllib.request.urlopen(req).read().decode("UTF-8")
weather = json.loads(raw_data)

# Initialize helper variables
smallest_wind = 0
biggest_wind = 0
smallest_city = ""
biggest_city = ""

# Find the strongest and weakest wind
for measurement in weather:
    wind = measurement["wind"]
    city = measurement["location"]

    if wind > biggest_wind:
        biggest_wind = wind
        biggest_city = city

    if wind < smallest_wind or smallest_wind == 0:
        smallest_wind = wind
        smallest_city = city

# Print the results
print(f"Strongest wind today at location: {biggest_city}, {biggest_wind} m/s")
print(f"Weakest wind today at location: {smallest_city}, {smallest_wind} m/s")