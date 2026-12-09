import math

a = float(input("Give the value of a: "))
b = float(input("Give the value of b: "))
c = float(input("Give the value of c: "))

discriminant = b ** 2 - 4 * a * c

x1 = (-b + math.sqrt(discriminant)) / (2 * a)
x2 = (-b - math.sqrt(discriminant)) / (2 * a)

print("The first value of x:", round(x1, 2))
print("The second value of x:", round(x2, 2))