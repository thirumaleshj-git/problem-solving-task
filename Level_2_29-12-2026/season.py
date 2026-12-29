# 4.Write a Python program that accepts a month number and displays the corresponding season:
# Months 3–5 → "Summer"
# Months 6–9 → "Monsoon"
# Months 10–11 → "Winter"
# Month 12, 1, or 2 → "Cool Season"
# Any other number → "Invalid month"


month=int(input("Enter a month number:"))


if month >=3 and month<=5:
    print("Summer")
elif month >=6 and month <=9:
    print("Monsoon")
elif month >=10 and month <=11:
    print("Winter")
elif month == 12 or month == 1 or month == 2:
    print("Cool Season")
else:
    print("Invalid month")