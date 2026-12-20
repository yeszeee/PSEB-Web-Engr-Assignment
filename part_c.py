#C.1
def greet(name, message="Good morning"):
    print(f"{message}, {name}!")

greet("Sana")
greet("Usman", "Good evening")

#C.2
def power(base, exp=2):
    return base ** exp
print(power(5), power(2, 10))

#C.3
def make_profile(name, age, city="Bahawalpur"):
    return f"{name}, {age}, {city}"
print(make_profile("Ali", 21))
print(make_profile(age=19, name="Hira", city="Multan"))

#C.4
def price_after_discount(price, discount=10):
    return price - (price * discount / 100)
print(price_after_discount(2000), price_after_discount(2000, 25))

#C.5
def student_card(name, roll, course="AI Web Engineering"):
    return f"{roll} | {name} | {course}"
print(student_card(roll=101, name="Zainab"))

# Think C: Default wale parameters baad me aane chahiye.
# Agar pehle likh dein jaise def f(a=1, b): to Python ko samajh nahi aata ke di hui value a ki hai ya b ki.
# Is liye Python SyntaxError deta hai.