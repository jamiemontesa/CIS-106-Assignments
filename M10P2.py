# JAMIE M10P2.py 10/30/2026

def wall_square_footage(length, width,height):
    wall_area = (2 * length * height) + (2 * width * height)
    return wall_area

def floor_area(length, width):
    area = length * width
    return area

response = input("Do you want to start the program? (yes or no): ")

while response.lower() == "yes":
    length = float(input("Enter length: "))
    width = float(input("Enter width: "))
    height = float(input("Enter height: "))

    wall_area = wall_square_footage(length, width, height)
    gallons = wall_area / 50

    print("Wall Square Footage: ", format(wall_area, ".2f"))
    print("Gallons of Paint Needed: ", format(gallons, ".2f"))

    # Bonus: Ceiling/Floor Area

    ceiling_floor_area = floor_area(length, width)
    ceiling_floor_gallons = ceiling_floor_area / 50

    print("Ceiling/Floor Area: ", format(ceiling_floor_area, ".2f"))
    print("Gallons of Varnish Needed: ", format(ceiling_floor_gallons, ".2f"))

    response = input("Do you want to start the program again? (yes or no): ")

print("End of Program")