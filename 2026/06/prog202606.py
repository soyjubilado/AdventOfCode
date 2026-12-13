#!/usr/bin/python3
# file created 2026-Dec-07 14:14
"""https://adventofcode.com/2026/day/6"""
from heapq import heappush, heappop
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
        print(f'{chain=}')
        next_link = [i for i in a_dict[next_link]
                     if (i in corners or i in edges) and i not in chain]
        if next_link:
            assert len(next_link) == 1
            next_link = next_link[0]
    return chain


def cost_grid(a_dict, start, target):
    """Create a cost grid of points from start to target using
       Dijkstra's algorithm."""
    costs = {start: 0}
    priority_q = [(0, start),]

    while target not in costs:
        current_val, cell = heappop(priority_q)
        neighbors = [v for v in a_dict[cell] if v not in costs]
        for n in neighbors:
            costs[n] = current_val + 1
            heappush(priority_q, (costs[n], n))
    return costs


def path_from_costs(costs, target, start, a_dict):
    """Given a cost grid, generate a path from start to target."""
    path = [target]
    while start not in path:
        current = path[-1]
        neighbors = sorted([n for n in a_dict[current] if n in costs],
                           key = lambda x: costs[x])
        predecessor = neighbors[0]
        path.append(predecessor)
    return path[::-1]


def part_1(a_dict):
    """Part 1."""
    size = int(sqrt(len(a_dict)))
    assert size % 2 == 1
    print(f'{size=}')
    # verify it's a square
    assert size ** 2 == len(a_dict)

    midpoint_offset = (size // 2) #dist from corner to midpoint
    print(f'{midpoint_offset=}')
    corners = {k:v for k, v in a_dict.items() if len(v) == 2}
    assert len(corners) == 4
    edges = {k:v for k, v in a_dict.items() if len(v) == 3}
    assert len(corners) + len(edges) == 4 * (size - 1)
    perimeter = gen_perimeter(corners, edges, a_dict)

    midpoint_1 = perimeter[midpoint_offset]
    # midpoint_2 = perimeter[midpoint_offset + size - 1]
    midpoint_3 = perimeter[midpoint_offset + (2 * (size - 1))]
    # midpoint_4 = perimeter[midpoint_offset + (3 * (size - 1))]
    # print(f'{midpoint_1=}')
    # print(f'{midpoint_2=}')
    # print(f'{midpoint_3=}')
    # print(f'{midpoint_4=}')
    start, target = midpoint_1, midpoint_3
    
    costs = cost_grid(a_dict, start, target)
    # print(costs)

    # generate a path from the cost grid
    path = path_from_costs(costs, target, start, a_dict)
    return path[midpoint_offset]


def part_2(lines):
    """Part 2."""
    return None


def main():
    """main"""
    lines = get_data(DATA)
    a_dict = adjacency_dict(lines)
    print(f'Part 1: {part_1(a_dict)}')
    # print(f'Part 2: {part_2(lines)}')


if __name__ == '__main__':
    main()
