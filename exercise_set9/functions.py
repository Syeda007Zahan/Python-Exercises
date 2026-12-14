# Exercise 9.1 - Show Personal Information
#
# AI USAGE DECLARATION:
# ChatGPT assisted me in understanding how to define a function
# using the def keyword and how to print information inside it.
# AI explained that this function should not have parameters
# because the exercise specifically requires no parameters.
# AI also explained how a function can be imported and called
# from another Python file.

# AI explained that this function has no parameters
# and prints three lines of personal information.
def show_personal_info():
    print("John Williams")
    print("Rovaniemi")
    print("Software engineer")




    # Exercise 9.2 - Count Seconds
    #
    # AI USAGE DECLARATION:
    # ChatGPT assisted me in understanding how to create a function
    # with three parameters and calculate total seconds.
    # AI explained the conversion of hours into seconds (hours * 3600),
    # minutes into seconds (minutes * 60), and adding the seconds.
    # AI also explained the difference between return and print.
    # The function returns the calculated value without printing it.

    def count_seconds(hours, minutes, seconds):
        # Convert hours and minutes into seconds and calculate the total.
        total_seconds = (hours * 3600) + (minutes * 60) + seconds

        # Return the result to the application.
        return total_seconds