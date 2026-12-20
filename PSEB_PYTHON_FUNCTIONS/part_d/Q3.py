def longest_word(*words):
    longest = words[0]
    for w in words:
        if len(w) > len(longest):
            longest = w
    return longest

print(longest_word("tea", "programming", "code"))
# Expected: programming