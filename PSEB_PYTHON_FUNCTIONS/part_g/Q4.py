def word_count(sentence):
    words = sentence.lower().split()
    result = {}
    for w in words:
        if w in result:
            result[w] += 1
        else:
            result[w] = 1
    return result

print(word_count("the cat and the dog and the bird"))
# Expected: {'the': 3, 'cat': 1, 'and': 2, 'dog': 1, 'bird': 1}