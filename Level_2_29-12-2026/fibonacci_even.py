#2.Print all only Even numbers occurring in a Fibonacci sequence appearing in a Fibonacci Sequence:
# Example n = 6
# Output is 2 8, 
# Explanation: 6 has 1 1 2 3 5 8
# In this only 2 and 8 appear in the sequence



n = int(input("Enter a number:"))

a=1
b=1

print("The Result is:", end=" ")

for i in range(n):
    if a % 2 ==0:
        print(a, end=" ")
    c=a+b
    a=b
    b=c