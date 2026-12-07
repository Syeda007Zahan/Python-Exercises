price = float(input("Give the price without VAT: "))
price_with_vat = price * 1.255
print("Price with VAT:", round(price_with_vat, 2), "€")