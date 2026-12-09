
import math

a = float(input("Give the first side: "))
b = float(input("Give the second side: "))
c = float(input("Give the third side: "))

box_volume = a * b * c

print("Box volume:", round(box_volume, 2), "m3")

r = float(input("Give the sphere radius: "))

sphere_volume = (4 / 3) * math.pi * (r ** 3)

print("Sphere volume:", round(sphere_volume, 2), "m3")
