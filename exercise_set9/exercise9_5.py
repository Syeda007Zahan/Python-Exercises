# Exercise 9.5 - Volume Calculator
# AI USAGE DECLARATION:
# ChatGPT assisted me in understanding how to build a menu-based
# calculator that uses separate functions from functions.py.
# AI explained the while loop, if-elif statements, user inputs,
# and how to pass parameters to functions.
# I learned how the application selects a calculation,
# receives the returned result, and displays it to the user.


# Import the three volume calculation functions from functions.py.
import functions

print(functions.__file__)
print(hasattr(functions, "box_volume"))
print([name for name in dir(functions) if "volume" in name])


# Keep the application running until the user chooses to stop.
while True:

    # Display the available calculation options.
    print("\nVolume Calculator")
    print("1 = Box")
    print("2 = Ball")
    print("3 = Pipe")
    print("0 = Stop application")

    # Ask the user to select an operation.
    operation = int(input("Choose an operation: "))

    # Stop the application when the user enters 0.
    if operation == 0:
        print("Application stopped.")
        break

    # Calculate the volume of a box.
    elif operation == 1:

        # Ask the user for the dimensions of the box.
        width = float(input("Enter width: "))
        height = float(input("Enter height: "))
        depth = float(input("Enter depth: "))

        # Call the box_volume function and store its returned result.
        result = functions.box_volume(width, height, depth)

        # Display the calculated volume.
        print("Volume:", result)

    # Calculate the volume of a ball.
    elif operation == 2:

        # Ask the user for the radius of the ball.
        radius = float(input("Enter radius: "))

        # Call the ball_volume function and store its returned result.
        result = functions.ball_volume(radius)

        # Display the calculated volume.
        print("Volume:", result)

    # Calculate the volume of a pipe.
    elif operation == 3:

        # Ask the user for the radius and length of the pipe.
        radius = float(input("Enter radius: "))
        length = float(input("Enter length: "))

        # Call the pipe_volume function and store its returned result.
        result = functions.pipe_volume(radius, length)

        # Display the calculated volume.
        print("Volume:", result)

    # Handle a selection that is not one of the available options.
    else:
        print("Invalid operation. Please choose 0, 1, 2, or 3.")