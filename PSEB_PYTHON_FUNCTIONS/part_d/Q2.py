def average(*marks):
    total = 0
    for m in marks:
        total += m
    return total / len(marks)

print(average(80, 90, 70), average(55, 65))
# Expected: 80.0 60.0