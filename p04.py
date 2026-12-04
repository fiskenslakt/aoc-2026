from collections import deque
from math import ceil

from aocd import data

# data = """rgbrgbrgbr
# ?rv
# o??v???y
# ??bg?v??
# ??b?????
# ???"""


def valid_instructions(potential_barcode, barcode):
    for x, y in zip(potential_barcode, barcode):
        if y == "?":
            continue
        if x != y:
            return False
    return True


barcodes = data.splitlines()
total_required_instructions = 0
# import pudb;pu.db
for barcode in barcodes:
    queue = deque([("", 0)])
    while queue:
        instructions, required_instructions = queue.popleft()

        if instructions:
            potential_barcode = (instructions * ceil(len(barcode) / len(instructions)))[: len(barcode)]
            if valid_instructions(potential_barcode, barcode):
                total_required_instructions += required_instructions
                break

        if barcode[len(instructions)] == "?":
            for new_instruction in "roygbv":
                queue.append(
                    (instructions + new_instruction, required_instructions + 1)
                )
        else:
            queue.append(
                (instructions + barcode[len(instructions)], required_instructions + 1)
            )

print(total_required_instructions)
