students = [("Ali", 72), ("Sara", 91), ("Hamza", 65)]

print(sorted(students, key=lambda s: s[1], reverse=True))
# Expected: [('Sara', 91), ('Ali', 72), ('Hamza', 65)]