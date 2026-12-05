import re
from collections import deque

LIMIT = 10000

def press(time, button):
    if button == "oct":
        new = int(f"{time:o}")
    elif button == "bksp":
        new = time // 10
    elif button.isdigit():
        new = time * 10 + int(button)
    elif button.startswith("*") and button[1:].isdigit():
        new = time * int(button[1:])
    elif button.startswith("/") and button[1:].isdigit():
        new = time // int(button[1:])
    else:
        new = int(str(time).replace(*button.split("->")))
    return new if new < LIMIT else time


def microwave_bfs(buttons, max_presses=None):
    seen = set([0])
    queue = deque([(0, 0)])

    while queue:
        time, presses = queue.popleft()
        if max_presses and presses == max_presses:
            continue
        for button in buttons:
            t = press(time, button)
            if t not in seen:
                seen.add(t)
                queue.append((t, presses + 1))

    return sum(seen)


with open("input.txt") as f:
    buttons = re.findall(r"\[(.*?)\]", f.read())

# Part 1
print(microwave_bfs(buttons, max_presses=3))
# Part 2
print(microwave_bfs(buttons))
