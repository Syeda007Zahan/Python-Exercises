# Exercise 8.6 - GUI Calculator
#
# AI USAGE DECLARATION:
# ChatGPT assisted me in understanding how to create a graphical
# user interface using Python's tkinter module. AI explained how
# to create labels, textboxes, and buttons, how to retrieve values
# from Entry widgets, and how to calculate the sum of input numbers.
# AI also explained how button commands execute functions and how
# to display the result in the GUI. I reviewed and tested the code
# to understand how each component works.

import tkinter as tk

# AI explained that Tk() creates the main application window.
window = tk.Tk()
window.title("Calculator")

# AI helped me understand how Label widgets display text
# beside the input textboxes.
tk.Label(window, text="Number 1").grid(row=0, column=0)
tk.Label(window, text="Number 2").grid(row=1, column=0)
tk.Label(window, text="Number 3").grid(row=2, column=0)

# AI explained that Entry widgets allow the user
# to enter numerical values into the GUI.
number1 = tk.Entry(window)
number2 = tk.Entry(window)
number3 = tk.Entry(window)

number1.grid(row=0, column=1)
number2.grid(row=1, column=1)
number3.grid(row=2, column=1)

# AI explained that a function can retrieve the textbox values,
# convert them into integers, and calculate their sum.
def calculate_result():
    total = int(number1.get()) + int(number2.get()) + int(number3.get())
    result_label.config(text=str(total))

# AI helped me understand how a Button's command
# connects the button click to a function.
result_label = tk.Label(window, text="")
result_label.grid(row=3, column=1)

tk.Button(window, text="Close app", command=window.destroy).grid(row=4, column=0)
tk.Button(window, text="Result", command=calculate_result).grid(row=4, column=1)

# AI explained that mainloop() keeps the GUI window running
# and allows the user to interact with its components.
window.mainloop()