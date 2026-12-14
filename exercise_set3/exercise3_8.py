# Exercise 3.8 - Order Price Calculator
# AI usage: ChatGPT helped me understand the calculation steps
# and organize the conditional statements.

# Ask for the order details
total_cost = float(input("Total cost of the order (€): "))
student = input("Are you a student? (y/n): ").lower()
vip = input("Are you a VIP customer? (y/n): ").lower()

# Ask for existing VIP points if the customer is a VIP
if vip == "y":
    vip_points = int(input("How many VIP points do you have? "))
else:
    vip_points = 0

# Ask for an optional discount code
discount_code = input("Discount code (or press Enter): ").upper()

# Apply the discount code
if discount_code == "FALL26":
    total_cost = total_cost * 0.90
elif discount_code == "BK2SCHOOL" and student == "y":
    total_cost = total_cost * 0.80

# Calculate VIP points and their discount
if vip == "y":
    new_points = int(total_cost // 10) * 100
    total_points = vip_points + new_points
    points_discount = (total_points // 1000) * 5
    total_cost = total_cost - points_discount

# Add postage if the final price is under 99 euros
if total_cost < 99:
    total_cost = total_cost + 7.95

# Display the final price
print(f"Final sum = {total_cost:.2f} €")