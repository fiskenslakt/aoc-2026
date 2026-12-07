from collections import defaultdict, deque
from copy import deepcopy

from aocd import data

# data = """7-8
# 6-9,8
# 1-4,6
# 5-7,6,2
# 9-2,4
# 3-1
# 8-3"""

# LIGHT1_COORD = (11,20)
LIGHT1_COORD = (47,30)
# LIGHT2_COORD = (10,22)
LIGHT2_COORD = (29,59)
# LIGHT3_COORD = (12,20)
LIGHT3_COORD = (56,35)
MYSTERY_LIGHT = "2026"


def rotate(x, y, r=1):
    n = grid_size - 1
    for _ in range(r):
        x, y = n - y, x
    return x, y


def flip(x, y):
    n = grid_size - 1
    return n - x, y


graph = defaultdict(set)

for line in data.splitlines():
    src_id, dest_ids = line.split("-")

    graph[src_id].update(set(dest_ids.split(",")))
    for dest_id in dest_ids.split(","):
        graph[dest_id].add(src_id)

grid_size = int(len(graph) ** 0.5)

graph2 = deepcopy(graph)
corners = set()
while len(graph2) > 5:
    for light_id, conns in graph2.items():
        if len(conns) <= 2:
            corners.add(light_id)

    for corner in corners:
        graph2.pop(corner, None)
        for conns in graph2.values():
            conns.discard(corner)

print("Part 1:", max(graph2, key=lambda k: len(graph2[k])))

origin_corner = next(corner for corner, conns in graph.items() if len(conns) == 2)
local_coordinates = {(0, 0): origin_corner}
tracked_nodes = {origin_corner}

for x in range(grid_size - 1):
    node = local_coordinates[(x, 0)]
    next_edge = next(
        child
        for child in graph[node]
        if len(graph[child] - tracked_nodes) <= 2 and child not in tracked_nodes
    )
    local_coordinates[(x+1, 0)] = next_edge
    tracked_nodes.add(next_edge)

for y in range(1, grid_size):
    for x in range(grid_size):
        above_node = local_coordinates[(x, y-1)]
        next_edge = next(
            child
            for child in graph[above_node]
            if child not in tracked_nodes
        )
        local_coordinates[(x, y)] = next_edge
        tracked_nodes.add(next_edge)

node_to_coord = {v:k for k, v in local_coordinates.items()}
n = grid_size - 1
nodes = [node_to_coord[node] for node in ('1', '2', '3')]
for rotation in range(4):
    transformed_nodes = [rotate(node[0], node[1], rotation) for node in nodes]
    deltas = set()
    for (x1, y1), (x2, y2) in zip(transformed_nodes, (LIGHT1_COORD, LIGHT2_COORD, LIGHT3_COORD)):
        deltas.add((x2-x1, y2-y1))

    if len(deltas) == 1:
        x, y = node_to_coord[MYSTERY_LIGHT]
        x, y = rotate(x, y, rotation)
        dx, dy = deltas.pop()
        print(x + dx, y + dy)

nodes = [flip(node[0], node[1]) for node in nodes]
for rotation in range(4):
    transformed_nodes = [rotate(node[0], node[1], rotation) for node in nodes]
    deltas = set()
    for (x1, y1), (x2, y2) in zip(transformed_nodes, (LIGHT1_COORD, LIGHT2_COORD, LIGHT3_COORD)):
        deltas.add((x2-x1, y2-y1))

    if len(deltas) == 1:
        x, y = node_to_coord[MYSTERY_LIGHT]
        x, y = rotate(*flip(x, y), rotation)
        dx, dy = deltas.pop()
        print(x + dx, y + dy)
