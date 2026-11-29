# Shop bill challenge
price = "1250.50"
qty = "3"

price_num = float(price)
qty_num = int(qty)

subtotal = price_num * qty_num
service = subtotal * 0.10
total = subtotal + service

print("Subtotal", subtotal)
print("Total", total)
print("Rounded", round(total))