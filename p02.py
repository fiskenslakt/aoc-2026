from aocd import data as program

ORDER = "roygbv"
n = len(ORDER)
graph = {
    w1: {w2: ((j - i - 1) % n) + 1 for j, w2 in enumerate(ORDER)}
    for i, w1 in enumerate(ORDER)
}

distance_1 = 0
distance_2 = 0

current_waypoint = "r"
for p in program:
    distance_1 += graph[current_waypoint][p]
    current_waypoint = p

rearranged_program = sorted(program, key=lambda w: graph["r"][w], reverse=True)
current_waypoint = "r"
for p in rearranged_program:
    distance_2 += graph[current_waypoint][p]
    current_waypoint = p

print("Part 1:", distance_1)
print("Part 2:", distance_2)
