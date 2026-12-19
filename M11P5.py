# Jamie M11P5.py 11/5/2026

total = 0
tax = 0


def compute_total(quantity, price):

    global total
    global tax

    total = quantity * price

    tax = total * 0.07


quantity = int(input("Enter quantity: "))
price = float(input("Enter unit price: "))

compute_total(quantity, price)

print("Total Price: $", format(total, ".2f"))
print("Sales Tax: $", format(tax, ".2f"))
