# Jamie M10P5.py 10/31/26

# Jamie M10P5.py 10/31/2026

def compute_assessed_value(county, market_value):

    if county == "Cook":
        percent = 0.90

    elif county == "Dupage":
        percent = 0.80

    elif county == "Mchenry":
        percent = 0.75

    elif county == "Kane":
        percent = 0.60

    else:
        percent = 0.70

    assessed_value = market_value * percent

    return assessed_value


total_market = 0
total_assessed = 0

response = input("Do you want to continue? Yes or No: ")

while response.lower() == "yes":

    county = input("Enter county: ").strip().title()
    market_value = float(input("Enter market value: "))

    if market_value < 0:
        print("Market value cannot be negative.")

    else:
        assessed_value = compute_assessed_value(county, market_value)

        total_market = total_market + market_value
        total_assessed = total_assessed + assessed_value

        print("County:", county)
        print("Assessed Value: $", format(assessed_value, ".2f"))

    response = input("Do you want to continue? Yes or No: ")

print("Total Market Values: $", format(total_market, ".2f"))
print("Total Assessed Values: $", format(total_assessed, ".2f"))
