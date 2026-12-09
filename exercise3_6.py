
year = int(input("Give year:\n"))

leap_year = False

if year % 400 == 0:
    leap_year = True
elif year % 100 == 0:
    leap_year = False
elif year % 4 == 0:
    leap_year = True

if leap_year:
    print("Leap year: YES")
else:
    print("Leap year: NO")
