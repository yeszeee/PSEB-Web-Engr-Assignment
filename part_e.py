#E.1
count = 0
def increase():
    global count
    count += 1
increase()
increase()
increase()
print(count)

#E.2
x = 10
def show():
    x = 5
    print("inside:", x)
show()
print("outside:", x)

#E.3
square = lambda n: n * n
print(square(9))

#E.4
add = lambda a, b: a + b
print(add(15, 25))

#E.5
nums = [1, 2, 3, 4, 5, 6]
print(list(map(lambda n: n * 2, nums)))

#E.6
print(list(filter(lambda n: n % 2 == 0, nums)))

#E.7
print(list(map(lambda n: n.capitalize(), ["ali", "sara", "hamza"])))

#E.8
students = [("Ali", 72), ("Sara", 91), ("Hamza", 65)]
print(sorted(students, key=lambda s: s[1], reverse=True))

#E.9
prices = [1200, 450, 3000, 800]
print(list(filter(lambda p: p > 1000, prices)))

#E.10
def apply_twice(func, value):
    return func(func(value))
print(apply_twice(lambda n: n + 3, 10))