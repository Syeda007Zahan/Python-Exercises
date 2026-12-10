# Exercise 3.7 - Shipment Cost Calculator
# AI usage: ChatGPT helped me understand the postage calculation logic.

# Ask for shipment type and weight
shipment_type = input("Letter or parcel (L/P): ").upper()
weight = int(input("Weight in grams: "))

# Calculate the postage cost
if shipment_type == "L":
    cost = 0.50

    if weight > 500:
        cost += (weight // 100) * 0.07

        fits_mailbox = input("Does it fit in the mailbox (y/n)? ").lower()

        if fits_mailbox == "n":
            cost += 2.00

    elif weight > 200:
        cost += (weight // 100) * 0.04

elif shipment_type == "P":
    cost = 2.00

    if weight > 500:
        cost += (weight // 100) * 0.14
    elif weight > 200:
        cost += (weight // 100) * 0.08

# Display the final cost
print(f"Postage cost: {cost:.2f} €")