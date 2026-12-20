#D.1
def add_all(*numbers):
    total = 0
    for n in numbers:
        total += n
    return total
print(add_all(5, 10), add_all(1, 2, 3, 4, 5))

#D.2
def average(*marks):
    return sum(marks) / len(marks)
print(average(80, 90, 70), average(55, 65))

#D.3
def longest_word(*words):
    longest = ""
    for w in words:
        if len(w) > len(longest):
            longest = w
    return longest
print(longest_word("tea", "programming", "code"))

#D.4
def print_details(**info):
    for key, value in info.items():
        print(f"{key}: {value}")
print_details(name="Ahmed", age=22, city="Karachi")

#D.5
def order_summary(customer, *items, **extras):
    print(f"Customer: {customer}")
    print(f"Items: {', '.join(items)}")
    for key, value in extras.items():
        print(f"{key} = {value}")
order_summary("Fatima", "Burger", "Fries", delivery="Yes", payment="Cash")

# Think D: *numbers ka type tuple hota hai, is liye isme kai values aa sakti hain.
# **info ka type dict hota hai, is me key aur value ke jore aate hain.
# print(type(numbers)) -> <class 'tuple'>
# print(type(info)) -> <class 'dict'>
