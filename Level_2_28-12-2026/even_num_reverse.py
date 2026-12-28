# 4.Print all the even numbers between a and b. Assume ( b > a and a, b are even)
# In reverse
# Input:
# 4
# 10
# Output:
# 10
# 8
# 6
# 4






a = int(input())
b = int(input())

for i in range(b, a - 1, -2):
    print(i)
