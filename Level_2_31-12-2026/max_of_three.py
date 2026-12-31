#2.Find the maximum of 3 numbers. 


a = int(input("Enter a number for a:"))
b = int(input("Enter a number for b:"))
c = int(input("Enter a number for c:"))

if a >= b and a >= c:
    print("The greatest number is a:",a)
elif b >= a and b >= c:
    print("The greatest number is b:",b)
else:
    print("The greatest number is c:",c)
