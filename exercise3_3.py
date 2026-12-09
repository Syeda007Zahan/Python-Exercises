
workhours = int(input("How many workhours this week?\n"))
hourly_wage = float(input("Your hourly salary?\n"))

if workhours <= 40:
    weekly_wage = workhours * hourly_wage
else:
    normal_wage = 40 * hourly_wage
    overtime_hours = workhours - 40
    overtime_wage = overtime_hours * hourly_wage * 1.5
    weekly_wage = normal_wage + overtime_wage

print(f"Your weekly wage: {weekly_wage:.2f}€")
