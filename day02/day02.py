from collections import Counter
from itertools import cycle

with open("input.txt") as f:
    plan = list(f.read()[::-1])

colors = cycle("roygbv")
robot = next(colors)
total = 0

while plan:
    goal = plan.pop()
    for i in range(1, 7):
        robot = next(colors)
        if robot == goal:
            total += i
            break
            
print(total)


with open("input.txt") as f:
    plan = Counter(f.read())
    
base = "vbgyorvbgyo"
colors = {base[i]: base[i:i+6] for i in range(6)}

robot = "r"
total = 0

while plan:
    for i, n in enumerate(colors[robot]):
        if n in plan:
            plan -= {n: 1}
            robot = n
            total += 6 - i
            break
            
print(total)
