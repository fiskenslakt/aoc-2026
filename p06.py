from collections import defaultdict

from aocd import data

# data = """7-8
# 6-9,8
# 1-4,6
# 5-7,6,2
# 9-2,4
# 3-1
# 8-3"""

graph = defaultdict(set)

for line in data.splitlines():
    src_id, dest_ids = line.split("-")

    graph[src_id].update(set(dest_ids.split(",")))
    for dest_id in dest_ids.split(","):
        graph[dest_id].add(src_id)

corners = set()
while len(graph) > 5:
    for light_id, conns in graph.items():
        if len(conns) <= 2:
            corners.add(light_id)

    for corner in corners:
        graph.pop(corner, None)
        for conns in graph.values():
            conns.discard(corner)

print(max(graph, key=lambda k: len(graph[k])))
