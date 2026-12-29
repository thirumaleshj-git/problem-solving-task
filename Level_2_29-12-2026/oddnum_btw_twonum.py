# 1.Given 2 numbers a, b (a < b), print all the odd numbers between a and b in a single line


a = int(input())
b = int(input())

for i in range(a, b + 1):
    if i % 2 != 0:
        print(i, end=" ")
