# JAMIE M10P1.py 10/30/2026

def compute_forecast(month, sales):
    month = month.lower()

    if month in ["jan", "feb","mar"]:
        forecast_percent = 0.10
    elif month in ["apr", "may", "jun"]:
        forecast_percent = 0.15
    elif month in ["jul", "aug", "sep"]:
        forecast_percent = 0.20
    elif month in ["oct", "nov", "dec"]:
        forecase_percent = 0.25
    else:
        forecast_percent = 0

    next_month_sales = sales * (1 + forecast_percent)
    return next_month_sales

response = input("Do you want to run the program? (Yes or No): ")

while response.lower() == "yes":
    last_name = input("Enter last name: ")
    month = input("Enter month: ")
    sales = float(input("Enter the sales amount: "))

    forecast = compute_forecast(month, sales)

    print("Last Name:", last_name)
    print("Next Month's Forecast: $", format(forecast, ".2f"))

    response = input("Do you want to run the program again? (Yes or No): ")

print("End of Program")
