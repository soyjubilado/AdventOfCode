#!/usr/bin/python3
# file created 2026-Dec-05 16:20
"""https://adventofcode.com/2026/day/5"""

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
    """Generate the append function for num."""
    def inner_f(total):
        total_new = (total * 10) + num
        return total_new if total_new < 10000 else total
    return inner_f


def multiply_func(num):
    """Generate the multiply function for num."""
    def inner_f(total):
        total_new = total * num
        return total_new if total_new < 10000 else total
    return inner_f


def intdiv_func(num):
    """Generate floor division for num."""
    def inner_f(total):
        total_new = total // num
        return total_new if total_new < 10000 else total
    return inner_f


def swap_func(num1, num2):
    """Generate swap digits function."""
    def inner_f(total):
        total_new = int(str(total).replace(num1, num2))
        return total_new if total_new < 10000 else total
    return inner_f


def octal(total):
    """Generate octal function."""
    total_new = int(oct(total)[2:])
    return total_new if total_new < 10000 else total


def bksp(total):
    """Generate truncate last digit function."""
    total_new = total // 10
    return total_new if total_new < 10000 else total


def parse_button(button):
    """Parse a button definition and return the function described."""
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


def raw_to_str(buttons_raw):
    """Turn '[9] [oct] [/2] into ['9', 'oct', '/2']"""
    return buttons_raw.replace('[', '').replace(']', '').split()


def part_1(buttons):
    """Part 1."""
    numbers_set = {0,}
    for i in range(1, 4):
        sub_buttons = product(buttons, repeat=i)
        for b in sub_buttons:
            n = reduce(lambda total, x: x(total), b, 0)
            numbers_set.add(n)
    return numbers_set


def part_2(numbers_set, buttons):
    """Part 2."""
    new_numbers = {b(n) for n in numbers_set for b in buttons
                   if b(n) not in numbers_set}
    while new_numbers:
        numbers_set = numbers_set.union(new_numbers)
        new_numbers = {b(n) for n in numbers_set for b in buttons
                       if b(n) not in numbers_set}
    return sum(numbers_set)


def main():
    """main"""
    buttons_raw = get_data(DATA)[0]
    buttons_str = buttons_raw.replace('[', '').replace(']', '').split()
    buttons = list(map(parse_button, buttons_str))

    numbers_set = part_1(buttons)
    print(f'Part 1: {sum(numbers_set)}')
    print(f'Part 2: {part_2(numbers_set, buttons)}')


if __name__ == '__main__':
    main()
    # test_reduce()
