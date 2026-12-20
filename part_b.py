#B.1

def square (n):
    return n * n
print(square(6), square(12))

#B.2

def area_reactangle(length, width):
    return length * width
print(area_reactangle(8, 5))

#B.3

def is_even(n):
    return n % 2 == 0
print(is_even(10)), (is_even(7))

#B.4

def c_to_f(celcius):
    return (celcius * 9/5) + 32
print(c_to_f(37), c_to_f(0))

#B.5

def max_of_three(a, b, c):
    if a >= b and a >= c:
        return a
    elif b >= a and b >= c:
        return b
    else:
        return c
print(max_of_three(12, 45, 9))

#B.6

def grade(marks):
    if marks >= 80:
        return "A"
    elif marks >= 70:
        return "B"
    elif marks >= 60:
        return "C"
    elif marks >= 50:
        return "D"
    else:
        return "F"
print(grade(85), grade(72), grade(41))

#B.7

def count_vowels(text):
    count = 0
    for ch in text.lower():
        if ch in "aeiou":
            count += 1
    return count
print(count_vowels("Bahawalpur"))

#B.8

def min_max(numbers):
    return min(numbers), max(numbers)
print (min_max([45, 12, 78, 3, 56]))
lowerst, highest = min_max([45, 12, 78, 3, 56])
print(lowerst, highest)

#B.9

def total_bill(prices):
    total = 0
    for p in prices:
        total += p
    return total
print(total_bill([250, 120, 80, 550]))

#B.10

def reverse_text(text):
    return text[::-1]
print(reverse_text("Python"))

#B.11

def is_palindrome(world):
    world = world.lower()
    return world == world[::-1]
print(is_palindrome("Madam"), is_palindrome("Lahore"))

# Think B: print wala function sirf screen pe dikhata hai, uski value save nahi hoti.
# return wala function value wapas deta hai, jise hum variable me save kar sakte hain.
# Is liye return wala behtar hai jab value aage use karni ho.