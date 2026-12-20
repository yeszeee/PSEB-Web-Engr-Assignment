def make_bill(item, price, qty=1):
    total = price * qty
    print(f"{item} x {qty} = {total}")

make_bill("Copy", 100)
make_bill("Pen", 50, 3)