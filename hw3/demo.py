def add(a, b):
    return a + b


def divide(a, b):
    if b == 0:
        raise ValueError("division by zero")
    return a / b

print(f"1 + 2 is {add(1,2)} and 4 / 2 is {divide(4,2)}")
