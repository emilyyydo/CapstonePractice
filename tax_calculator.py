def calculate_total_price(price, tax_rate):
	return price + (price*tax_rate/100)

price = float(input("Enter price: $"))
tax_rate = float(input("Enter tax rate %: "))

total = calculate_total_price(price, tax_rate)
print(f"Total: ${total:.2f}")
