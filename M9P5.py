# Jamie M9P5.py 10/27/2026

def compute_tuition(credithours, districtcode):
    if districtcode == "I":
        tuition = credithours * 250
    elif districtcode == "O":
        tuition = credithours * 550
    else:
        tuition = 0

    return tuition


totaltuition = 0

while True:
    answer = input("Enter Y to continue or N to stop: ")

    if answer.upper() == "N":
        break

    lastname = input("Enter student last name: ")
    credithours = int(input("Enter credit hours: "))
    districtcode = input("Enter district code (I or O): ").upper()

    if districtcode not in ("I", "O"):
        print("Invalid district code. Student not counted.")
        continue

    tuitionowed = compute_tuition(credithours, districtcode)

    print("Student Last Name:", lastname)
    print("Tuition Owed: $", format(tuitionowed, ".2f"))

    totaltuition = totaltuition + tuitionowed

print("Total Tuition Owed: $", format(totaltuition, ".2f"))

