
# Exercise 1.4 - Convert Minutes into Hours and Minutes

# AI usage: ChatGPT helped me understand integer input
# and the division and remainder operators.
minutes = int(input("Give minutes: "))

# Calculate the number of full hours and remaining minutes.
hours = minutes // 60
remaining_minutes = minutes % 60

# Display the result on the same line.
# AI usage: ChatGPT helped me format the output.
print(f"{hours}h {remaining_minutes}min")

