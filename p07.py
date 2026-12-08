import re

from aocd import data

# data = """A is at 10606,13707
# B is +17,-161 from A
# C is -91,+60 from D
# E is at 10379,13888
# G is +0,-0 from H
# SHOVEL is between F and C
# F is at 9960,13817
# D is between E and B"""



def dfs(loc):
    instruction = instructions[loc]
    if instruction["loc"] == "at":
        return instruction["x"], instruction["y"]
    elif instruction["loc"] == "from":
        x, y = dfs(instruction["from"])
        return x + instruction["x"], y + instruction["y"]
    elif instruction["loc"] == "between":
        x1, y1 = dfs(instruction["a"])
        x2, y2 = dfs(instruction["b"])
        return (x1 + x2) // 2, (y1 + y2) // 2


at_loc_pattern = re.compile(r"([A-Z]+) is at (\d+),(\d+)")
from_loc_pattern = re.compile(r"([A-Z]+) is ([-+]?\d+),([-+]?\d+) from ([A-Z]+)")
between_loc_pattern = re.compile(r"([A-Z]+) is between ([A-Z]+) and ([A-Z]+)")

instructions = {}

for line in data.splitlines():
    if m := at_loc_pattern.match(line):
        instructions[m[1]] = {"loc": "at", "x": int(m[2]), "y": int(m[3])}
    elif m := from_loc_pattern.match(line):
        instructions[m[1]] = {"loc": "from", "from": m[4], "x": int(m[2]), "y": int(m[3])}
    elif m := between_loc_pattern.match(line):
        instructions[m[1]] = {"loc": "between", "a": m[2], "b": m[3]}

print("Part 1:", dfs("SHOVEL"))

