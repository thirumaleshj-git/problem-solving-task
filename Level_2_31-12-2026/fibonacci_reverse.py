#1.Print the Fibonacci sequence in reverse on one line


n = int(input("Enter the number:"))
fib = []
a = 0
b = 1

for i in range(n):
    fib = [a] + fib
    c = a + b
    a = b
    b = c

print(*fib)
