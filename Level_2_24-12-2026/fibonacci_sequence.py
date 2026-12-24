# 4.Fibonacci Sequence for n = 6, 

# If n =0 , print 0, n = 1, print 1. Assume n >= 0
# Input:
# 6
# Output:
# 1 1 2 3 5 8

# Input:
# 0
# Output:
# 0

n = int(input())

if n == 0:
    print(0)
else:
    a = 1
    b = 1
    for i in range(n):
        print(a, end=" ")
        c = a + b  
        a = b       
        b = c       
