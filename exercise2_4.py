
outside_km = int(input("Kilometers outside urban area: "))
urban_km = int(input("Kilometers within urban area: "))

outside_consumption = outside_km * 5.1 / 100
urban_consumption = urban_km * 7.5 / 100

total_consumption = outside_consumption + urban_consumption

print("Consumption:", round(total_consumption, 2), "l")
