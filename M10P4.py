# Jamie M10P4.py 10/31/26

def compute_ticket(miles):

    if miles >= 30:
        price = 12

    elif miles >= 20:
        price = 10

    elif miles >= 10:
        price = 8

    else:
        price = 5

    return price


total_tickets = 0

response = input("Do you want to continue? Yes or No: ")

while response.lower() == "yes":

    last_name = input("Enter last name: ")
    miles = float(input("Enter miles from downtown Chicago: "))

    if miles < 0:
        print("Miles cannot be negative.")

    else:
        ticket_price = compute_ticket(miles)

        total_tickets = total_tickets + ticket_price

        print("Last Name:", last_name)
        print("Ticket Price: $", format(ticket_price, ".2f"))

    response = input("Do you want to continue? Yes or No: ")

print("Total Ticket Prices: $", format(total_tickets, ".2f"))
