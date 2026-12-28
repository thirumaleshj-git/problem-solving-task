# 3.A bank allows a withdrawal only if the requested amount is less than or equal to the account balance.
# Otherwise, display "Insufficient Balance".
# Calculate the remaining balance when the withdrawal is possible.




balance = int(input())
amount = int(input())

if amount <= balance:
    remaining = balance - amount
    print(remaining)
else:
    print("Insufficient Balance")
