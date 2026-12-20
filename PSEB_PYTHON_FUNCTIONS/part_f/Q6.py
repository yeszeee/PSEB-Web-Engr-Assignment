def digit_sum(n):
    if n == 0:
        return 0
    return (n % 10) + digit_sum(n // 10)

print(digit_sum(4567))
# Expected: 22
# Think: agar base case bhool jayen to function rukta hi nahi, RecursionError aata hai