# int("3.5") chalane pe ye error aata hai:
# ValueError: invalid literal for int() with base 10: '3.5'

# Fix: Pehle float me badlo, phir int me
print(int(float("3.5")))