#G.1

def calculator(a, b, op):
    if op == "+":
        return a + b
    elif op == "-":
        return a - b
    elif op == "*":
        return a * b
    elif op == "/":
        if b == 0:
            return "Cannot divide by zero"
        return a / b
    else:
        return "Unknown operation"
print(calculator(10, 5, "+"), calculator(10, 5, "/"), calculator(10, 0, "/"), calculator(10, 5, "%"))

#G.2

def electricity_bill(units):
    if units <= 100:
        return units * 10
    elif units <= 200:
        return 100*10 + (units-100)*15
    else:
        return 100*10 + 100*15 + (units-200)*20
print(electricity_bill(80), electricity_bill(150), electricity_bill(250))

#G.3

def check_password(p):
    if len(p) < 8:
        return "Weak: too short"
    has_digit = False
    has_capital = False
    for ch in p:
        if ch.isdigit():
            has_digit = True
        if ch.isupper():
            has_capital = True
    if not has_digit:
        return "Weak: add a number"
    if not has_capital:
        return "Weak: add a capital letter"
    return "Strong"
print(check_password("abc"))
print(check_password("abcdefgh"))
print(check_password("abcdefg1"))
print(check_password("Rohi2026x"))

#G.4

def word_count(sentence):
    words = sentence.lower().split()
    result = {}
    for w in words:
        result[w] = result.get(w, 0) + 1
    return result
print(word_count("the cat and the dog and the bird"))

#G.5 grade wala function B6 se dobara
def grade(marks):
    if marks >= 80: return "A"
    elif marks >= 70: return "B"
    elif marks >= 60: return "C"
    elif marks >= 50: return "D"
    else: return "F"

def report_card(name, *marks):
    total = sum(marks)
    avg = round(total / len(marks), 1)
    return f"{name}: total {total}, average {avg}, grade {grade(avg)}"
print(report_card("Ayesha", 78, 85, 92))

#G.6

def atm(balance, amount):
    if amount <= 0:
        return ("Invalid amount", balance)
    if amount > balance:
        return ("Insufficient balance", balance)
    if amount % 500 != 0:
        return ("Enter a multiple of 500", balance)
    return ("Please collect your cash", balance - amount)
print(atm(10000, 3500))
print(atm(10000, 2300))
print(atm(2000, 5000))

#G.7

def is_prime(n):
    if n < 2:
        return False
    for i in range(2, int(n**0.5)+1):
        if n % i == 0:
            return False
    return True

def primes_between(a, b):
    result = []
    for n in range(a, b+1):
        if is_prime(n):
            result.append(n)
    return result
print(is_prime(29), is_prime(21))
print(primes_between(10, 30))


