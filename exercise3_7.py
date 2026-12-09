
shipment_type = input("Give type (L/P):\n").upper()
weight = int(input("Give weight (grams):\n"))

if shipment_type == "L":
    cost = 0.50

    if weight >= 200 and weight <= 500:
        cost = cost + (weight // 100) * 0.04
    elif weight > 500:
        cost = cost + (weight // 100) * 0.07

        mailbox = input("Does it fit the mailbox (Y/N):\n").upper()
        if mailbox == "N":
            cost = cost + 2

elif shipment_type == "P":
    cost = 2.00

    if weight >= 200 and weight <= 500:
        cost = cost + (weight // 100) * 0.08
    elif weight > 500:
        cost = cost + (weight // 100) * 0.14

print(f"Shipment cost: {cost:.2f} €")
