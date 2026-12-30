#1.Print the n terms after the kth term of a Fibonacci Sequence. 

# Sample Input
# N = 7
# K = 3

# Output
# 3
# 5
# 8
# 13


# You print only the Fibonacci terms coming after the coming after the k
# So for n = 7, the series is 1 1 2 3 5 8 13, we skip the first three terms 1 1 2 and print
# 3 5 8 13


n = int(input("Enter the number:"))
k = int(input("Enter the number:"))

a = 1
b = 1

for i in range(1, n + 1):
    if i > k:
        print(a)
    c = a + b
    a = b
    b = c
