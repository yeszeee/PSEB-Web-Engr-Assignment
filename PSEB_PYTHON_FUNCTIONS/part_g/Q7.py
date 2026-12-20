def is_prime(n):
    if n < 2:
        return False
    for i in range(2, n):
        if n % i == 0:
            return False
    return True

def primes_between(a, b):
    result = []
    for n in range(a, b + 1):
        if is_prime(n):
            result.append(n)
    return result

print(is_prime(29), is_prime(21))
print(primes_between(10, 30))
# Expected:
# True False
# [11, 13, 17, 19, 23, 29]