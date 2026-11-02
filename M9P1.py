# Jamie M9P1.py 10/24/2026


def compute_total(quantity, price):
    total = quantity * price

    if total > 10000:
        total = total * 0.90

    return total


totalExtPrice = 0

while True:
    answer = input("Enter Y to continue or N to stop: ")

    if answer.upper() == "N":
        break

    qty = int(input("Enter quantity: "))
    unitprice = float(input("Enter unit price: "))

    extprice = compute_total(qty, unitprice)

    print("Quantity:", qty)
    print("Unit Price: $", format(unitprice, ".2f"))
    print("Extended Price: $", format(extprice, ".2f"))

    totalExtPrice = totalExtPrice + extprice

print("Total Extended Price: $", format(totalExtPrice, ".2f"))

