from itertools import batched, count, zip_longest
from collections import deque
from math import ceil
from functools import cache
from heapq import heappop, heappush

from aocd import data

# data = """rgbrgbrgbr
# ?rv
# o??v???y
# ??bg?v??
# ??b?????
# ???"""

# data = """rro??
# ?g
# ?g???
# ??r?????
# ??g?
# ??
# yy?v?o
# ???v
# b?g??
# ?y??v?or
# ????r?o
# ??
# ?????
# ?r??v?r"""


# def valid_instructions(potential_barcode, barcode):
#     for x, y in zip(potential_barcode, barcode):
#         if y == "?":
#             continue
#         if x != y:
#             return False
#     return True


barcodes = data.splitlines()
total_required_instructions = 0
for barcode in barcodes:
    for i in count(start=1):
        for batch in zip_longest(*batched(barcode, i), fillvalue="?"):
            if len(set(filter(lambda bar: bar!="?", batch))) > 1:
                break
        else:
            total_required_instructions += i
            break

print("Part 1:", total_required_instructions)

giant_barcode = "".join(data.splitlines())
for i in count(start=1):
    for batch in zip_longest(*batched(giant_barcode, i), fillvalue="?"):
        if len(set(filter(lambda bar: bar!="?", batch))) > 1:
                break
    else:
        total_required_instructions = i
        break

print("Part 2:", total_required_instructions)

exit()

import pudb;pu.db
total_required_instructions = 0
for barcode in barcodes:
    # queue = deque([("", 0)])
    queue = [(0, "")]
    while queue:
        # instructions, required_instructions = queue.popleft()
        required_instructions, instructions = heappop(queue)

        if instructions:
            potential_barcode = (instructions * ceil(len(barcode) / len(instructions)))[: len(barcode)]
            if valid_instructions(potential_barcode, barcode):
                total_required_instructions += required_instructions
                break

        if barcode[len(instructions)] == "?":
            for new_instruction in "roygbv":
                heappush(
                    queue,
                    (required_instructions + 1, instructions + new_instruction)
                )
                # queue.append(
                #     (instructions + new_instruction, required_instructions + 1)
                # )
        else:
            heappush(
                queue,
                (required_instructions + 1, instructions + barcode[len(instructions)])
            )
            # queue.append(
            #     (instructions + barcode[len(instructions)], required_instructions + 1)
            # )

print("Part 1:", total_required_instructions)

# @cache
# def dfs(instructions, barcode, required_instructions):
#     if instructions:
#         potential_barcode = (instructions * ceil(len(barcode) / len(instructions)))[: len(barcode)]
#         if valid_instructions(potential_barcode, barcode):
#             return required_instructions

#     potential_required_instructions = []

#     if barcode[len(instructions)] == "?":
#         for new_instruction in "roygbv":
#             potential_required_instructions.append(
#                 dfs(instructions + new_instruction, barcode, required_instructions + 1)
#             )

#     else:
#         potential_required_instructions.append(
#             dfs(instructions + barcode[len(instructions)], barcode, required_instructions + 1)
#         )

#     return min(potential_required_instructions)


# import pudb;pu.db
# print(dfs("", giant_barcode, 0))
