#!/usr/bin/python3
# file created 2026-Dec-02 08:55
"""https://adventofcode.com/2026/day/02"""

from functools import reduce

DATA = 'testdata202602.txt'
DATA = 'data202602.txt'


def get_data(datafile):
    """Read input into a list of lines."""
    with open(datafile, mode='r', encoding='utf-8') as fh:
        lines = [i.strip() for i in fh]
    return lines


def distance(a, b):
    """Compute distance between colors a and b."""
    colors = 'roygbv'
    width = len(colors)
    if a == b:
        return width
    return (colors.index(b) - colors.index(a) + width) % width


def sum_distance(x, y):
    """Function for the reduce.
    Arguments:
        x: (total, start_color)
        y: end_color
    Returns:
        (total, end_color)
    """
    return x[0] + distance(x[1], y), y


def part_1(prog):
    """Part 1."""
    return reduce(sum_distance, prog, (0, 'r'))[0]


def part_2(prog):
    """Part 2."""
    return part_1(sorted(prog, key='rvbgyo'.index))


def main():
    """main"""
    prog = get_data(DATA)[0]
    print(f'Part 1: {part_1(prog)}')
    print(f'Part 2: {part_2(prog)}')


if __name__ == '__main__':
    main()
