#!/usr/bin/python3
# file created 2026-Dec-05 16:20
"""https://adventofcode.com/2026/day/5"""

from h_test import h_test
from functools import reduce
from itertools import product

DATA = 'data202605.txt'
# DATA = 'testdata202605.txt'


class ButtonNotFound(Exception):
    """No such button"""


def get_data(datafile):
    """Read input into a list of lines."""
    with open(datafile, mode='r', encoding='utf-8') as fh:
        lines = [i.strip() for i in fh]
    return lines


def append_func(num):
    def inner_f(total):
        return (total * 10) + num
    return inner_f


def multiply_func(num):
    def inner_f(total):
        return total * num
    return inner_f


def intdiv_func(num):
    def inner_f(total):
        return total // num
    return inner_f


def swap_func(num1, num2):
    def inner_f(total):
        return int(str(total).replace(num1, num2))
    return inner_f


def octal(total):
    return int(oct(total)[2:])


def bksp(total):
    return total // 10


def parse_button(button):
    if len(button) == 1:
        return append_func(int(button))
    if button.startswith('*'):
        assert len(button) == 2
        return multiply_func(int(button[1]))
    if button.startswith('/'):
        assert len(button) == 2
        return intdiv_func(int(button[1]))
    if '->' in button:
        assert len(button) == 4
        return swap_func(button[0], button[-1])
    if button == 'oct':
        return octal
    if button == 'bksp':
        return bksp
    raise ButtonNotFound


def part_1(buttons):
    """Part 1."""
    numbers_set = {0,}
    for i in range(1, 4):
        sub_buttons = product(buttons, repeat=i)
        for b in sub_buttons:
            n = reduce(lambda total, x: x(total), b, 0)
            numbers_set.add(n)
    return numbers_set


def part_2(lines):
    """Part 2."""
    return None


def raw_to_str(buttons_raw):
    return buttons_raw.replace('[', '').replace(']', '').split()


def mash_buttons(n_buttons):
    """Takes a list of n functions, reduces them starting with 0."""
    return reduce(lambda total, x: x(total), n_buttons, 0)


def test_reduce():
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


def main():
    """main"""
    buttons_raw = get_data(DATA)[0]
    buttons_str = buttons_raw.replace('[', '').replace(']', '').split()
    buttons = list(map(parse_button, buttons_str))

    print(f'Part 1: {sum(part_1(buttons))}')
    # print(f'Part 2: {part_2(lines)}')


if __name__ == '__main__':
    main()
    # test_reduce()
