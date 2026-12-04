from itertools import batched, count, zip_longest

from aocd import data

barcodes = data.splitlines()
giant_barcode = "".join(data.splitlines())
barcodes.append(giant_barcode)
required_instructions = []

for barcode in barcodes:
    for i in count(start=1):
        for batch in zip_longest(*batched(barcode, i), fillvalue="?"):
            if len(set(filter(lambda bar: bar != "?", batch))) > 1:
                break
        else:
            required_instructions.append(i)
            break

print("Part 1:", sum(required_instructions[:-1]))
print("Part 2:", required_instructions[-1])
