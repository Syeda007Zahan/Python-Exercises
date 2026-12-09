
temperature = int(input("Give the temperature: "))

if temperature <= 10:
    print("COLD")
elif temperature <= 15:
    print("CHILLY")
elif temperature <= 20:
    print("NORMAL TEMPERATURE")
elif temperature <= 25:
    print("WARM")
else:
    print("HOT")
