salary = float(input("Your monthly salary: "))
tax_percentage = float(input("Your tax percentage: "))

taxes = salary * tax_percentage / 100
earnings = salary - taxes

print("Earnings:", round(earnings, 2), "€")
print("Taxes:", round(taxes, 2), "€")