#1. Fibonacci Sequence: Print the last 2 terms of the sequence. Assume n >= 1
# Sample Input:
# 6
# Output:
# 5 8
# Sample Input:
# 1
# Output:
# 0 1


n = int(input())

a = 0
b = 1

for i in range(1, n):
    c = a + b
    a = b
    b = c

print(a, b)
