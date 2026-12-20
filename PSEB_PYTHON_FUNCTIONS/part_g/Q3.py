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
# Expected:
# Weak: too short
# Weak: add a number
# Weak: add a capital letter
# Strong