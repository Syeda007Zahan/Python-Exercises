# Exercise 5.5 - Month Name Lookup
# AI usage: ChatGPT helped me understand and structure the code.

months = ("January", "February", "March", "April", "May", "June",
          "July", "August", "September", "October", "November", "December")

month_number = int(input("Give the number of month: "))

print(months[month_number - 1])