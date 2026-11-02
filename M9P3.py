# Jamie M9P3.py 10/26/2026


def compute_mpg(miles, gallons):
    if gallons == 0:
        mpg = 0
    else:
        mpg = miles / gallons

    return mpg

tripCount = 0

while True:
    answer = input("Enter Y to continue or N to stop: ")

    if answer.upper() == "N":
        break

    city = input("Enter destination city: ")
    miles = float(input("Enter miles traveled: "))
    gallons = float(input("Enter gallons used: "))

    mpg = compute_mpg(miles, gallons)

    print("Destination City:", city)
    print("Miles Traveled:", miles)
    print("Miles Per Gallon:", format(mpg, ".2f"))

    tripCount = tripCount + 1

print("Total Number of Trips:", tripCount)

