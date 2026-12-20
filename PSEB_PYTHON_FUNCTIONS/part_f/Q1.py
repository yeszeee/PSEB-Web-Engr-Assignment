def countdown(n):
    if n == 0:
        print("Go!")
    else:
        print(n)
        countdown(n - 1)

countdown(3)
# Expected:
# 3
# 2
# 1
# Go!