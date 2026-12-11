ch = input("Enter one character: ")

if ch.isdigit():
    print("Digit")
elif ch.isalpha():
    if ch.lower() in "aeiou":
        print("Vowel")
    else:
        print("Consonant")
else:
    print("Special character")