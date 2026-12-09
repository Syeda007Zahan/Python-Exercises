
import math

a = float(input("Give the first leg: "))
b = float(input("Give the second leg: "))

c = math.sqrt(a**2 + b**2)

print("Hypotenuse:", round(c, 2), "m")
