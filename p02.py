from aocd import data as program, submit

from collections import deque

# import pudb;pu.db

waypoints = deque("roygbv")
distance = 0

for p in program:
    steps = 1
    waypoints.rotate(-1)
    while True:
        if waypoints[0] == p:
            distance += steps
            break
        else:
            waypoints.rotate(-1)
            steps += 1

print("Part 1:", distance)
# submit(distance)

def x(y):
    D = {"r":6, "o":1, "y": 2, "g":3, "b":4, "v":5}
    return D[y]

new_program = sorted(program, key=x, reverse=True)

waypoints = deque("roygbv")
distance = 0

for p in new_program:
    steps = 1
    waypoints.rotate(-1)
    while True:
        if waypoints[0] == p:
            distance += steps
            break
        else:
            waypoints.rotate(-1)
            steps += 1

submit(distance)
