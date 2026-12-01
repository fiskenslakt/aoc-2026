from collections import Counter
from functools import reduce
from operator import mul

from aocd import data

container_ids = Counter(map(int, data.splitlines()))

print("Part 1:", reduce(mul, (id for id, _ in container_ids.most_common(3))))
print("Part 2:", reduce(mul, (id for id, _ in container_ids.most_common()[-3:])))
