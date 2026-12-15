# Exercise 9.7 - Weekly Wage Calculator using functions
# This application asks for workhours and hourly salary.
# AI helped me understand how to divide the calculation into functions.
# I reviewed and tested the code.

# Import the calculation function.
import functions


# Function to run the weekly wage application.
def weekly_wage_application():

    # Ask the user for the number of workhours.
    workhours = float(input("How many workhours this week? "))

    # Ask the user for the hourly salary.
    hourly_wage = float(input("Your hourly salary? "))

    # Call the function to calculate the weekly wage.
    weekly_wage = functions.calculate_weekly_wage(workhours, hourly_wage)

    # Display the weekly wage rounded to two decimals.
    print("Your weekly wage:", round(weekly_wage, 2))


# Start the application.
weekly_wage_application()