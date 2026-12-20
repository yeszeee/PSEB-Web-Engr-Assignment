def is_palindrome(word):
    word = word.lower()
    return word == word[::-1]

print(is_palindrome("Madam"), is_palindrome("Lahore"))
# Expected: True False
# Think: print karne wali function result ko store nahi kar sakti, return wali kar sakti hai