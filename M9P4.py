# Jamie M9P4.py 10/26/2026

def compute_rate(jobcode):
    if jobcode == "L":
        rate = 25
    elif jobcode == "A":
        rate = 30
    elif jobcode == "J":
        rate = 50
    else:
        rate = 0

    return rate


totalGrossPay = 0

while True:
    answer = input("Enter Y to continue or N to stop: ")

    if answer.upper() == "N":
        break

    lastname = input("Enter employee last name: ")
    jobcode = input("Enter job code (L, A, J): ").upper()
    hours = float(input("Enter hours worked: "))

    rate = compute_rate(jobcode)

    if jobcode not in ("L", "A", "J"):
        print("Invalid job code. Employee not counted.")
        continue

    if hours > 40:
        overtimeHours = hours - 40
        grossPay = (40 * rate) + (overtimeHours * rate * 1.5)
    else:
        grossPay = hours * rate

    print("Employee Last Name:", lastname)
    print("Gross Pay: $", format(grossPay, ".2f"))

    totalGrossPay = totalGrossPay + grossPay

print("Total Gross Pay: $", format(totalGrossPay, ".2f"))
