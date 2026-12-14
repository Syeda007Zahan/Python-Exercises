# Exercise 3.3 - Weekly Wage
# AI usage: ChatGPT helped me understand overtime wage calculations.

# Ask for weekly work hours and hourly wage.
work_hours = int(input("How many workhours this week? "))
hourly_wage = float(input("Your hourly salary? "))

# Calculate weekly wage, including overtime.
if work_hours <= 40:
    weekly_wage = work_hours * hourly_wage
else:
    regular_wage = 40 * hourly_wage
    overtime_wage = (work_hours - 40) * hourly_wage * 1.5
    weekly_wage = regular_wage + overtime_wage

# Print the total wage rounded to two decimals.
print(f"Your weekly wage: {weekly_wage:.2f}€")