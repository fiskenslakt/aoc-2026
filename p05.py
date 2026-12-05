import re
from itertools import product
from collections import defaultdict

from aocd import data

# data = """[9] [*9] [/2] [1->9] [oct] [bksp]
# """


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


# def dfs(display=0, numbers=None):
#     if numbers is None:
#         numbers = defaultdict(set)

#     for button in buttons:
#         new_display = microwave(button, display=display)
#         if button not in numbers[display]:
#             numbers[display].add(button)
#             dfs(display=new_display, numbers=numbers)

#     return numbers


buttons = re.findall(r"\[(.+?)\]", data)

numbers = set()

for presses in range(1, 4):
    for pushed_buttons in product(buttons, repeat=presses):
        display = microwave(*pushed_buttons)
        numbers.add(display)

print("Part 1:", sum(numbers))
# print(sorted(numbers))
# import pudb;pu.db
# numbers = dfs()

from collections import deque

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
# print("Part 2:", sum(numbers))
# print(sorted(numbers))
