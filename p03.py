from collections import defaultdict

from aocd import data


def is_square(x, y, size):
    a = forest[(x, y)]
    b = forest[(x + size, y)]
    c = forest[(x, y + size)]
    d = forest[(x + size, y + size)]
    return a == b == c == d == "#"


def num_rotated_squares(x, y, size):
    squares = 0
    for rotation in range(size):
        a = forest[(x, y)]
        bx, by = x + size - rotation, y + rotation
        b = forest[bx, by]
        cx, cy = bx - rotation, by + size - rotation
        c = forest[(cx, cy)]
        dx, dy = cx - size + rotation, cy - rotation
        d = forest[(dx, dy)]

        squares += a == b == c == d == "#"

    return squares


forest = defaultdict(lambda: ".")
for j, row in enumerate(data.splitlines()):
    for i, cell in enumerate(row):
        forest[(i, j)] = cell

length, width = j, i
squares = 0
rotated_squares = 0
for size in range(1, length + 1):
    for y in range(length):
        for x in range(width):
            if forest[(x, y)] == ".":
                continue
            squares += is_square(x, y, size)
            rotated_squares += num_rotated_squares(x, y, size)

print("Part 1:", squares)
print("Part 2:", rotated_squares)
