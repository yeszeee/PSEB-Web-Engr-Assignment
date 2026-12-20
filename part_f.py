#F.1

def countdown(n):
    if n == 0:
        print("Go!")
    else:
        print(n)
        countdown(n - 1)
countdown(3)

#F.2

def factorial(n):
    if n == 0 or n == 1:
        return 1
    return n * factorial(n - 1)
print(factorial(5))

#F.3

def sum_to(n):
    if n == 1:
        return 1
    return n + sum_to(n - 1)
print(sum_to(10))

#F.4

def fib(n):
    if n == 0:
        return 0
    if n == 1:
        return 1
    return fib(n-1) + fib(n-2)
print([fib(i) for i in range(10)])

#F.5 - without ** or loops, recursion se
def power(base, exp):
    if exp == 0:
        return 1
    return base * power(base, exp - 1)
print(power(3, 4))

#F.6

def digit_sum(n):
    if n == 0:
        return 0
    return (n % 10) + digit_sum(n // 10)
print(digit_sum(4567))

# Think F: Agar base case bhool jayen to function khud ko bar bar call karta rahega, kabhi rukega nahi.
# Is se Python RecursionError deta hai, matlab function ne limit cross kar li hai.

