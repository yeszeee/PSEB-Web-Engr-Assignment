def total_bill(prices):
    total = 0
    for p in prices:
        total += p
    return total

print(total_bill([250, 120, 80, 550]))
# Expected: 1000