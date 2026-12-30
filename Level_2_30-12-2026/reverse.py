#4.Given two positive integers a and b such that a < b (a is always lesser than b), print all the integers between a and b in reverse order. 
# Input:
# a = 5
# b = 11
# Output
# 11
# 10
# 9
# 8
# 7
# 6
# 5

a = int(input("Enter the number:"))
b = int(input("Enter the number:"))

for i in range(b, a - 1, -1):
    print(i)
