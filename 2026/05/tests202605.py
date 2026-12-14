#!/usr/bin/env python3
"""Unit tests for prog202605."""

from functools import reduce
from prog202605 import raw_to_str, parse_button


def test_reduce():
    """Test all the functions."""
    cases = [
             ['[9] [oct] [bksp]', 1],
             ['[9] [/2] [/2]', 2],
             ['[9] [/2]', 4],
             ['[9] [oct] [/2]', 5],
             ['[9] [*9] [bksp]', 8],
             ['[9]', 9],
             ['[9] [oct]', 11],
             ['[9] [oct] [oct]', 13],
             ['[9] [/2] [*9]', 36],
             ['[9] [*9] [/2]', 40],
             ['[9] [9] [/2]', 49],
             ['[9] [*9]', 81],
             ['[9] [*9] [1->9]', 89],
             ['[9] [9]', 99],
             ['[9] [oct] [9]', 119],
             ['[9] [*9] [oct]', 121],
             ['[9] [9] [oct]', 143],
             ['[9] [*9] [*9]', 729],
             ['[9] [*9] [9]', 819],
             ['[9] [9] [*9]', 891],
             ['[9] [9] [9]', 999],
            ]
    for c in cases:
        buttons_raw, expected = c
        buttons_str = raw_to_str(buttons_raw)
        buttons = list(map(parse_button, buttons_str))
        actual = reduce(lambda total, x: x(total), buttons, 0)
        passing = 'PASS' if actual == expected else 'FAIL'
        print(f'{passing}: {buttons_str} -> {actual} (expected {expected})')


test_reduce()
