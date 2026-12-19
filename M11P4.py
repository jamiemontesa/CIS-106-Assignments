# Jamie M11P4.py 11/4/2026

def compute_bowling(score1, score2, score3, handicap):

    total = score1 + score2 + score3

    average = total / 3

    average_handicap = average + handicap

    return average, average_handicap


last_name = input("Enter bowler last name: ")

score1 = int(input("Enter game 1 score: "))
score2 = int(input("Enter game 2 score: "))
score3 = int(input("Enter game 3 score: "))

handicap = int(input("Enter handicap: "))

average, adjusted_average = compute_bowling(score1, score2, score3, handicap)

print("Bowler Last Name:", last_name)
print("Average Score:", format(average, ".2f"))
print("Average With Handicap:", format(adjusted_average, ".2f"))
