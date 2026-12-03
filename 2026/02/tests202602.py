#!/usr/bin/env python3
"""Unit tests for prog202602"""

from h_test import h_test
from prog202602 import distance, part_1, part_2


def test_distance():
    """Unit test for distance()."""
    # roygbv
    cases = [[('r', 'r'), 6],
                     [('r', 'g'), 3],
                     [('r', 'b'), 4],
                     [('b', 'v'), 1],
                    ]
    h_test(cases, distance, unpack=True)


def test_part_1():
    """Unit test for part 1."""
    cases = [['roygbv', 11],
             ['vbgyor', 30],
             ['vvvvvv', 35],
            ]
    h_test(cases, part_1)


def test_part_2():
    """Unit test for part 2."""
    cases = [['rybryb', 32],
             ['vrvbvg', 33],
             ['groovyyoyo', 55],
             ['roygbvroygbvroygbv', 103],
            ]
    h_test(cases, part_2)


if __name__ == '__main__':
    test_distance()
    test_part_1()
    test_part_2()
