balance = 0
transaction = input()
while transaction != "":
    operation, amount = transaction.split()
    if operation == "D":
        balance += int(amount)
    else:
        balance -= int(amount)
    transaction = input()
print(balance)
