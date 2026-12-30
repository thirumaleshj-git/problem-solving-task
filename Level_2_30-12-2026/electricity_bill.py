#3.Write a program to calculate the electricity bill for a customer based on their monthly usage in kilowatt-hours (kWh).
# The billing rates vary by usage levels:
# For the first 100 kWh, the rate is ₹8 per kWh.
# For the next 200 kWh (from 101 to 300 kWh), the rate is ₹12 per kWh.
# For any usage above 300 kWh, the rate is ₹15 per kWh.
# For usage = 350 kWh:
# First 100 kWh = 100 × ₹8 = ₹800
# Next 200 kWh = 200 × ₹12 = ₹2400
# Remaining 50 kWh = 50 × ₹15 = ₹750
# Total Bill = ₹800 + ₹2400 + ₹750 = 3950







usage = int(input())

if usage <= 100:
    bill = usage * 8
elif usage <= 300:
    bill = (100 * 8) + (usage - 100) * 12
else:
    bill = (100 * 8) + (200 * 12) + (usage - 300) * 15

print(bill)
