#2.Write a Python program that takes a number n as input and prints:
# If n is divisible by 3, print Fizz
# If n is divisible by 5, print Buzz
# If n is divisible by both 3 and 5, print FizzBuzz
# Otherwise, print n3. 


n=int(input("Enter the number:"))


if n % 3==0 and n % 5==0:
    print("FizzBuzz")
elif n % 3==0:
    print("Fizz")
elif n % 5==0:
    print("Buzz")

else:
    print(n)