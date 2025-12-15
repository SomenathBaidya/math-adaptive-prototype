import random

def generate_puzzle(level):
    if level == "Easy":
        a = random.randint(1, 10)
        b = random.randint(1, 10)
        return f"{a} + {b}", a + b

    if level == "Medium":
        a = random.randint(10, 30)
        b = random.randint(1, 10)
        return f"{a} - {b}", a - b

    if level == "Hard":
        a = random.randint(2, 10)
        b = random.randint(2, 10)
        return f"{a} * {b}", a * b
