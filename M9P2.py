# Jamie 10/26/2026

def compute_average(hits, atbats):
    if atbats == 0:
        average = 0
    else:
        average = hits / atbats

    return average


playercount = 0

while True:
    answer = input("Enter Y to continue or N to stop: ")

    if answer.upper() == "N":
        break

    lastname = input("Enter player's last name: ")
    hits = int(input("Enter number of hits: "))
    atbats = int(input("Enter number of at bats: "))

    battingaverage = compute_average(hits, atbats)

    print("Player Last Name:", lastname)
    print("Batting Average:", format(battingaverage, ".3f"))

    playercount = playercount + 1

print("Total Number of Players:", playercount)
