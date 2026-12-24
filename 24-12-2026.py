# 1. Write a Python program that takes a number n as input and prints:


# If n is divisible by 3, print Fizz
# If n is divisible by 5, print Buzz
# If n is divisible by both 3 and 5, print FizzBuzz
# Otherwise, print n


n = int(input())

if n % 3 == 0 and n % 5 == 0:
    print("FizzBuzz")
elif n % 3 == 0:
    print("Fizz")
elif n % 5 == 0:
    print("Buzz")
else:
    print(n)


# 2.You are given a  2 digit positive number ‘n’. You have to tell whether a number is great or not. A great number is a number whose sum of digits let (m) and product of digits let(j) when summed together gives the number back

# m+j=n
# Input Description:
# You are given a number n;
# Output Description:
# Print Great if a number is great else print the no
# # Sample Input :
# 59
# Sample Output :
# Great


n = int(input())

tens = n // 10
ones = n % 10

m = tens + ones      
j = tens * ones     

if m + j == n:
    print("Great")
else:
    print("no")
    
    
    
# 3.Accumulation Challenge
# Write a Python program that takes 3 positive numbers as input:
# InitialValue
# dailyIncrease
# days
# The program should calculate the total over the given number of days.
# Assumptions:
# All three input values are positive numbers.
# days will be a positive integer.
# No need to handle invalid or negative inputs.
# Example:
# Input:
# 5
# 2
# 10

# Output:
# 140


initial_value = int(input())
daily_increase = int(input())
days = int(input())

total = 0
current_value = initial_value

for _ in range(days):
    total += current_value
    current_value += daily_increase

print(total)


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
