# Jamie M11P1.py 11/2/2026

def compute_discount(quantity, price, discount_rate):

    total = quantity * price

    discount_amount = total * discount_rate

    discounted_price = total - discount_amount

    return discount_amount, discounted_price


quantity = int(input("Enter quantity: "))
price = float(input("Enter unit price: "))
discount_rate = float(input("Enter discount rate (example 0.10): "))

discount, final_price = compute_discount(quantity, price, discount_rate)

print("Quantity:", quantity)
print("Unit Price: $", format(price, ".2f"))
print("Discount Amount: $", format(discount, ".2f"))
print("Discounted Price: $", format(final_price, ".2f"))
