from collections import Counter
from math import prod

with open("input.txt") as f:
    ids = Counter(map(int, f))

print(prod(x for x, _ in ids.most_common()[:3]))
print(prod(x for x, _ in ids.most_common()[-3:]))
