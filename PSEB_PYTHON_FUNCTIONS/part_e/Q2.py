x = 10

def show():
    x = 5
    print("inside:", x)

show()
print("outside:", x)
# Expected:
# inside: 5
# outside: 10
# Think: andar wali x local hai, bahar wali x ko change nahi karti