# 2.You are the newly hired programmer for a Cab company. You need to write
# Code logic to calculate the total cost of a ride. Here is the breakdown of cost
# For a premium ride, it's 30 INR per KM,
# For a Luxury ride, it's 20 INR per KM,
# For an ordinary ride, it's 15 INR per KM.
# You need to calculate the total cost ‘c’ for a given number of kms ‘k’ and type of ride ‘t’
# Tax is fixed at 10% on the total amount
# Type of ride ‘t’ will be given by the user.
# t = ‘P’ is a premium ride,
# t = ‘L’ is a luxury ride,
# t = ‘O’ is Ordinary ride.

# Sample Input: (Need to read 2 inputs separately; the first line consists of the type of ride, the
# second is the number of kms driven for the customers)
# P
# 10
# Sample Output:
# 330

# Explanation
# Since the type of ride is Premium, the cost per km is 30, so for 10 km it's 30 multiplied by 10
# which is 300 rupees. 10% of 300 is 30, so 300 + 30 = 330


t = input("P,L,O"  "||Enter the ride type:")
k = int(input())

c = 0

if t == 'P' or t == 'p':
    c = k * 30
elif t == 'L' or t == 'l':
    c = k * 20
elif t == 'O' or t == 'o':
    c = k * 15

c = c + (c * 10 / 100)
print(c)
