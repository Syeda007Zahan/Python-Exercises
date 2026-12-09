
total_cost = float(input("Give the total cost (€): "))
student = input("Are you a student (Y/N)? ").upper()
vip = input("Are you a VIP customer (Y/N)? ").upper()

vip_points = 0
if vip == "Y":
    vip_points = int(input("How many VIP points do you have? "))

discount_code = input("Give a discount code (or press Enter): ").upper()

if discount_code == "FALL26":
    total_cost = total_cost * 0.90
elif discount_code == "BK2SCHOOL" and student == "Y":
    total_cost = total_cost * 0.80

if vip == "Y":
    new_points = int(total_cost // 10) * 100
    vip_points = vip_points + new_points
    discount = (vip_points // 1000) * 5
    total_cost = total_cost - discount

if total_cost < 99:
    total_cost = total_cost + 7.95

print(f"Final sum = {total_cost:.2f} €")
