def min_max(numbers):
    smallest = numbers[0]
    largest = numbers[0]
    for n in numbers:
        if n < smallest:
            smallest = n
        if n > largest:
            largest = n
    return smallest, largest

print(min_max([45, 12, 78, 3, 56]))
lowest, highest = min_max([45, 12, 78, 3, 56])
print(lowest, highest)
# Expected:
# (3, 78)
# 3 78