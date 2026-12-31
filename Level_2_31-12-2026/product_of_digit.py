#4.Product of digits of an integer without converting into a string. 


n = int(input("Enter a number:"))

if n == 0:
    product = 0
else:
    product = 1
    while n > 0:
        digit = n % 10
        product = product * digit
        n = n // 10

print(product)
