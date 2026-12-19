# JAMIE M10P3.py 10/31/2026

def compute_price(msrp, make, model, electric):

    if electric == "Y":
        percent = 0.30

    elif make == "Honda" and model == "Accord":
        percent = 0.10

    elif make == "Toyota" and model == "Rav4":
        percent = 0.15

    else:
        percent = 0.05

    discount = msrp * percent

    new_msrp = msrp - discount

    tax = new_msrp * 0.07

    total_price = new_msrp + tax

    return total_price


total_msrp = 0
total_sales = 0

response = input("Do you want to continue? Yes or No: ")

while response.lower() == "yes":

    make = input("Enter car make: ").strip().title()
    model = input("Enter car model: ").strip().title()
    electric = input("Is the car electric? Y or N: ").strip().upper()
    msrp_input = input("Enter MSRP: ").strip()
    if msrp_input == "":
        print("MSRP cannot be empty.")
    else:
        try:
            msrp = float(msrp_input)
        except ValueError:
            print("Invalid MSRP. Please enter a numeric value.")

    if electric not in ["Y", "N"] or msrp < 0:
        print("Invalid vehicle information.")

    else:
        sales_price = compute_price(msrp, make, model, electric)

        total_msrp = total_msrp + msrp
        total_sales = total_sales + sales_price

        print("Make:", make)
        print("Model:", model)
        print("Final Sales Price: $", format(sales_price, ".2f"))

    response = input("Do you want to continue? Yes or No: ")

print("Total MSRP: $", format(total_msrp, ".2f"))
print("Total Sales Prices: $", format(total_sales, ".2f"))

