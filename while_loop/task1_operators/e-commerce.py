item_price = 750
quantity = 4
discount_percent = 10

total_price = item_price * quantity
discount = total_price * discount_percent / 100
amount_after_discount = total_price - discount

delivery_charge = 50 if amount_after_discount < 2000 else 0

final_amount = amount_after_discount + delivery_charge

print("Final Amount =", final_amount)