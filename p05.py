import re
from itertools import product

from aocd import data

# data = """[9] [*9] [/2] [1->9] [oct] [bksp]
# """

buttons = re.findall(r"\[(.+?)\]", data)

numbers = set()

for presses in range(1, 4):
    for pushed_buttons in product(buttons, repeat=presses):
        display = 0

        for button in pushed_buttons:
            if len(button) == 1:
                if display == 0:
                    display = int(button)
                else:
                    display = int(str(display) + button)
            elif len(button) == 2:
                op, n = button
                if op == "/":
                    display //= int(n)
                elif op == "*":
                    display *= int(n)
                else:
                    raise ValueError("Invalid button")
            elif "->" in button:
                a, *_, b = button
                display = int(str(display).replace(a, b))
            elif button == "oct":
                display = int(oct(display)[2:])
            elif button == "bksp":
                if display > 9:
                    display = int(str(display)[:-1])
                else:
                    display = 0

            numbers.add(display)

print(sum(numbers))
