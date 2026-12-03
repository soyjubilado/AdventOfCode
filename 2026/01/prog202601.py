#!/usr/bin/python3
# file created 2026-Dec-01 08:15
"""https://adventofcode.com/2026/day/01"""

from collections import Counter
from functools import reduce
from operator import mul

DATA = 'data202601.txt'
#DATA = 'testdata202601.txt'


def get_data(datafile):
    """Read input into a list of lines."""
    with open(datafile, mode='r', encoding='utf-8') as fh:
        lines = [int(i.strip()) for i in fh]
    return lines


def main():
    """main"""
    lines = get_data(DATA)
    frequencies = Counter(lines)
    pairs = sorted([(freq, num) for num, freq in frequencies.items()])
    most = list(v for f, v in pairs[-3:])
    least = list(v for f, v in pairs[:3])
    print(f'Part 1: {reduce(mul, most)}')
    print(f'Part 2: {reduce(mul, least)}')


if __name__ == '__main__':
    main()
