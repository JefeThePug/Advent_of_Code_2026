import numpy as np

from itertools import product
from numpy.lib.stride_tricks import sliding_window_view


def rotated_square_indices(n):
    for a, b in product(range(1, n), repeat=2):
        if a + b == n + 1:
            yield (0, -a, -1, -b), (-a, -1, -b, 0)

            
with open("input.txt") as f:
    grid = np.array([list(row) for row in f.read().splitlines()])

part_one_squares = part_two_squares = 0
    
for win in range(2, grid.shape[0] + 1):
    windows = sliding_window_view(grid, (win, win))
    
    corners = windows[..., [0, 0, -1, -1], [0, -1, 0, -1]]
    regular_squares = np.sum(np.all(corners == "#", axis=-1))
    part_one_squares += regular_squares
    part_two_squares += regular_squares
    
    for A, B in rotated_square_indices(win):
        corners = windows[..., A, B]
        part_two_squares += np.sum(np.all(corners == "#", axis=-1))
    
print(part_one_squares)
print(part_two_squares)
