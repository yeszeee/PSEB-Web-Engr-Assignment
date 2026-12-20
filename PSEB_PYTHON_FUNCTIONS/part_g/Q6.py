def atm(balance, amount):
    if amount <= 0:
        return ("Enter a positive amount", balance)
    if amount > balance:
        return ("Insufficient balance", balance)
    if amount % 500 != 0:
        return ("Enter a multiple of 500", balance)
    return ("Please collect your cash", balance - amount)

print(atm(10000, 3500))
print(atm(10000, 2300))
print(atm(2000, 5000))
# Expected:
# ('Please collect your cash', 6500)
# ('Enter a multiple of 500', 10000)
# ('Insufficient balance', 2000)