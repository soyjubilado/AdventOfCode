#!/usr/bin/python3
# file created 2026-Dec-07 14:14
"""https://adventofcode.com/2026/day/6"""

from math import sqrt

DATA = 'data202606.txt'
# DATA = 'testdata202606.txt'


def get_data(datafile):
    """Read input into a list of lines."""
    with open(datafile, mode='r', encoding='utf-8') as fh:
        lines = [i.strip() for i in fh]
    return lines


def invert_dict(my_dict):
    """Given a dict, ensure that all the values also show up as keys
       and the keys as values."""
    new_dict = my_dict.copy()
    for key, vals in my_dict.items():
        for v in vals:
            new_set = new_dict.get(v, set())
            new_set.add(key)
            new_dict[v] = new_set
    return new_dict


def adjacency_dict(lines):
    """From the input lines, generate an adjacency dictionary."""
    adj_dict = {}
    for line in lines:
        key, val_strings = line.split('-')
        k = int(key)
        vals = [int(v) for v in val_strings.split(',')]
        adj_dict[k] = set(vals)
    adj_dict = invert_dict(adj_dict)
    return adj_dict


def gen_perimeter(corners, edges, a_dict):
    """Given the corners, edges, and adjacency dictionary, return a list of
       the perimeter nodes starting from one (arbitrary) corner.
    """
    start = list(corners.keys())[0]
    chain = [start]
    next_link = list(corners[start])[0]
    while next_link:
        chain.append(next_link)
        next_link = [i for i in a_dict[next_link]
                     if (i in corners or i in edges) and i not in chain]
        if next_link:
            assert len(next_link) == 1
            next_link = next_link[0]
    return chain


def neighbor(v, a_dict, grid):
    """Return the sole possible neighbor of v or raise exception."""
    candidates = [i for i in a_dict[v] if i not in grid.values()]
    assert len(candidates) == 1
    return candidates[0]


def gen_coordinates(a_dict, size, perimeter):
    """Build a dictionary of coordinates from the a_dict."""
    grid = {}
    row_items = perimeter[:size]
    for r in range(size):
        for col, val in enumerate(row_items):
            grid[(col, r)] = val
        if r < (size - 1):
            next_items = [neighbor(v, a_dict, grid) for v in row_items]
            row_items = next_items
    return grid


def rotate_grid(grid):
    """Rotate a square grid.
       Grid is a dictionary of coordinates. Assume origin at (0, 0)."""
    max_y = max(y for x, y in grid)
    new_grid = {}
    for c, val in grid.items():
        x, y = c
        x2 = y
        y2 = max_y - x
        new_grid[(x2, y2)] = val
    return new_grid


def flip_grid(grid):
    """Mirror the grid left to right."""
    all_x = [x for x, y in grid]
    min_x, max_x = min(all_x), max(all_x)
    new_grid = {}
    for c, val in grid.items():
        x, y = c
        x2 = max_x - x + min_x
        new_grid[(x2, y)] = val
    return new_grid


def part_1(a_dict, size, perimeter):
    """Part 1."""
    grid = gen_coordinates(a_dict, size, perimeter)
    mid = size//2
    return grid[mid, mid]


def check_123(grid):
    """Check coords for 1, 2, 3 for this grid.
    Target values:
        1: (47, 30)
        2: (29, 59)
        3: (56, 35)
    """
    inverse = {v: k for k, v in grid.items()}
    x1, y1 = inverse[1]
    xd, yd = 47 - x1, 30 - y1
    x1 += xd
    y1 += yd
    x2, y2 = inverse[2]
    x2 += xd
    y2 += yd
    x3, y3 = inverse[3]
    x3 += xd
    y3 += yd
    if (x2, y2) == (29, 59) and (x3, y3) == (56, 35):
        xx, yy = inverse[2026]
        xx += xd
        yy += yd
        return (xx, yy)
    return None


def part_2(a_dict, size, perimeter):
    """Part 2."""
    grid = gen_coordinates(a_dict, size, perimeter)
    grids = []
    for _ in range(4):
        grid = rotate_grid(grid)
        grids.append(grid.copy())

    grid = flip_grid(grid)
    for _ in range(4):
        grid = rotate_grid(grid)
        grids.append(grid.copy())

    for g in grids:
        answer = check_123(g)
        if answer is not None:
            return answer
    return None


def main():
    """main"""
    lines = get_data(DATA)
    a_dict = adjacency_dict(lines)
    size = int(sqrt(len(a_dict)))
    corners = {k:v for k, v in a_dict.items() if len(v) == 2}
    edges = {k:v for k, v in a_dict.items() if len(v) == 3}
    perimeter = gen_perimeter(corners, edges, a_dict)
    print(f'Part 1: {part_1(a_dict, size, perimeter)}')
    print(f'Part 2: {part_2(a_dict, size, perimeter)}')


if __name__ == '__main__':
    main()
