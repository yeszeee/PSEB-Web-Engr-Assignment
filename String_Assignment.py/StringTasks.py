# Task 1
print("Quetta")
print('Quetta')
print("It's a sunny day in Lahore")
print('Our teacher said "Well done"')

# Task 2
city = "Bahawalpur"
print(city)
address = """House 12, Street 5
Model Town
Bahawalpur"""
print(address)

# Task 3
word = "Pakistan"
print(word[0])
print(word[3])
print(word[-1])

# Task 4
for letter in "Multan":
    print(letter)

# Task 5
print(len("Islamabad"))
print(len("Minar e Pakistan"))
# 16 hai kyunke spaces bhi count hote hain, 14 letters + 2 spaces = 16

# Task 6
sentence = "Python is easy and fun"
print("easy" in sentence)
print("hard" not in sentence)
if "fun" in sentence:
    print("Yes, 'fun' is present.")
if "boring" not in sentence:
    print("No, 'boring' is NOT present.")

# Task 7
city = "Faisalabad"
print(city[0:6])
print(city[:3])
print(city[6:])
print(city[-4:-1])
print(city[-1])

# Task 8
phone = "0300-1234567"
print(phone[:4])
print(phone[5:])
print(phone[-3:])

# Task 9
s = " welcome to python class "
print(s.strip())
print(s.strip().upper())
print("PYTHON IS FUN".lower())

# Task 10
line = "I live in Lahore"
print(line.replace("Lahore", "Karachi"))
print(line)
# line change nahi hui kyunke replace() nayi string banata hai

# Task 11
print("Ali,Sara,Hamza".split(","))
print("Lahore-Multan-Quetta".split("-"))

# Task 12
first = "Ayesha"
last = "Khan"
print(first + last)
print(first + " " + last)
print("Welcome, " + first + " " + last + "!")

# Task 13
age = 20
print(f"Ayesha is {age} years old.")

# Task 14
price = 250
qty = 3
print(f"Price: {price:.2f} PKR")
print(f"Total for {qty} items: {price * qty} PKR")

# Task 15
print("She said \"Pakistan Zindabad\"")
print('It\'s a holiday today')
print("C:\\Users\\Ali")
print("Lahore\nKarachi")
print("Name:\tSara")

# Task 16
print("minar e pakistan".title())
print("quetta".capitalize())
print("ISLAMABAD".lower().capitalize())

# Task 17
text = "banana bread"
print(text.count("a"))
print(text.find("bread"))
print(text.find("cake"))
# -1 ka matlab hai "cake" text me mila hi nahi

# Task 18
print("Bahawalpur".startswith("Baha"))
print("Bahawalpur".endswith("pur"))
print("2026".isdigit())
print("20 26".isdigit())
# False hai kyunke space digit nahi hota
print("Lahore".isalpha())
print("Lahore2026".isalpha())

# Task 19
print("-".join(["Lahore", "Multan", "Quetta"]))
print(" ".join(["Pakistan", "Zindabad"]))

# Task 20
email = " Hamza.Ali@Gmail.com "
clean = email.strip().lower()
print(clean)
print("@" in clean)
print(clean.endswith(".com"))
at = clean.find("@")
print(at)
username = clean[:at]
print(username)
print(f"Username: {username}")