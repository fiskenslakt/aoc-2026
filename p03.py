from aocd import data, submit

# data = """#####
# #####
# #####
# #####
# #####"""

# data = """#.#.#
# .....
# #.#.#
# .....
# #.#.#"""


def is_square(x, y, size):
    a = forest[(x, y)]
    b = forest[(x + size, y)]
    c = forest[(x, y + size)]
    d = forest[(x + size, y + size)]
    return a == b == c == d == "#"


forest = {}
for j, row in enumerate(data.splitlines()):
    for i, cell in enumerate(row):
        forest[(i, j)] = cell

length, width = j, i
# import pudb;pu.db
squares = 0
for size in range(1, length + 1):
    for y in range(length - size + 1):
        for x in range(width - size + 1):
            squares += is_square(x, y, size)

submit(squares)
