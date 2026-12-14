# Exercise 2.1 - Box and Sphere Volume
# AI usage: ChatGPT helped me understand the formulas
# and format the output to two decimal places.

# Ask for the three sides of the box.
a = float(input("Give the first side:\n"))
b = float(input("Give the second side:\n"))
c = float(input("Give the third side:\n"))

# Calculate the box volume.
box_volume = a * b * c
print(f"Box volume: {box_volume:.2f} m3")

# Ask for the sphere radius.
radius = float(input("Give the sphere radius:\n"))

# Calculate sphere volume using the power operator.
sphere_volume = (4 / 3) * 3.14159 * radius ** 3
print(f"Sphere volume: {sphere_volume:.1f} m3")