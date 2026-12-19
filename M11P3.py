# JAMIE M11P3.py 11/4/2026

def compute_sales(sales):

    if sales > 100000:
        commission = sales * 0.10

    else:
        commission = sales * 0.05

    next_year_target = sales * 0.05

    return commission, next_year_target


last_name = input("Enter salesperson last name: ")

sales = float(input("Enter sales amount: "))

commission, target = compute_sales(sales)

print("Salesperson Last Name:", last_name)
print("Commission: $", format(commission, ".2f"))
print("Next Year Target: $", format(target, ".2f"))
