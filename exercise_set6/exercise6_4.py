# Exercise 6.4 - Product Identifier List
# AI usage: ChatGPT helped me understand and structure the code.

products = [
    "K1565_2017_ST7745",
    "T2432_2019_EE84",
    "T8551_2018_XA413",
    "T3345_2019_JK142",
    "Y5132_2019_HJ2",
    "Y76715_2017_AB3",
    "E98144_2018_2T1",
    "T7733_2020_CE55",
    "E7614_2021_XZA784",
    "E9722_2017_MNEH67",
    "Y82018_2020_FI95",
    "T61827_2021_IA293",
    "E9152_2019_TY5",
    "T774_2021_OB672"
]

# Ask the user for a year
year = int(input("Give the year: "))

# Check each product identifier
for product in products:
    parts = product.split("_")

    # Print only the order code if the year matches
    if parts[1] == str(year):
        print(parts[0])