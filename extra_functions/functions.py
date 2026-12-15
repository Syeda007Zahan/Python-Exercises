# Exercise 9.7 - Weekly Wage Calculator
# This function calculates the weekly wage, including overtime.

# Function to calculate the weekly wage.
def calculate_weekly_wage(workhours, hourly_wage):

    # Calculate the wage without overtime.
    if workhours <= 40:
        weekly_wage = workhours * hourly_wage

    # Calculate the wage with overtime.
    else:
        regular_wage = 40 * hourly_wage
        overtime_hours = workhours - 40
        overtime_wage = overtime_hours * hourly_wage * 1.5

        # Add regular wage and overtime wage.
        weekly_wage = regular_wage + overtime_wage

    # Return the calculated weekly wage.
    return weekly_wage