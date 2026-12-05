import re
from collections import defaultdict, deque
from itertools import product

from aocd import data


def microwave(*pushed_buttons, display=0):
    for button in pushed_buttons:
        if len(button) == 1:
            if display == 0:
                display = int(button)
            elif len(str(display)) < 4:
                display = int(str(display) + button)
        elif len(button) == 2:
            op, n = button
            if op == "/":
                display //= int(n)
            elif op == "*":
                if display * int(n) <= 9999:
                    display *= int(n)
            else:
                raise ValueError("Invalid button")
        elif "->" in button:
            a, *_, b = button
            display = int(str(display).replace(a, b))
        elif button == "oct":
            if int(oct(display)[2:]) <= 9999:
                display = int(oct(display)[2:])
        elif button == "bksp":
            if display > 9:
                display = int(str(display)[:-1])
            else:
                display = 0

    return display


buttons = re.findall(r"\[(.+?)\]", data)

numbers = set()

for presses in range(1, 4):
    for pushed_buttons in product(buttons, repeat=presses):
        display = microwave(*pushed_buttons)
        numbers.add(display)

print("Part 1:", sum(numbers))

queue = deque([0])
seen = defaultdict(set)

while queue:
    display = queue.popleft()

    for button in buttons:
        if button in seen[display]:
            continue

        seen[display].add(button)
        new_display = microwave(button, display=display)
        if new_display in seen:
            continue

        queue.append(new_display)

print("Part 2:", sum(seen.keys()))
