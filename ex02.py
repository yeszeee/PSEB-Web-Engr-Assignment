age = int(input("Enter your age: "))

if age >= 18:
    print("Eligible to vote")
else:
    print (f"Not eligible, wait {18 - age} more years")