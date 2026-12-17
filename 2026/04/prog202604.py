#!/usr/bin/python3
# file created 2026-Dec-16 16:40
"""https://adventofcode.com/2026/day/4"""
import itertools

DATA = 'data202604.txt'
DATA = 'testdata202604.txt'


def get_data(datafile):
    """Read input into a list of lines."""
    with open(datafile, mode='r', encoding='utf-8') as fh:
        lines = [i.strip() for i in fh]
    return lines


def conform(substr, line):
    """True if the substr repeated can build the line."""
    # print(f'conform {substr} {line}')
    built = substr
    while len(built) < len(line):
        built += substr
    built = built[:len(line)]
    for idx, c in enumerate(built):
        if line[idx] != '?' and c != line[idx]:
            return False
    return True


def fill_in(substr, fill):
    """Given a substr with one or more ?, fill it it with letters from fill."""
    assert substr.count('?') == len(fill)
    while fill:
        substr = substr.replace('?', fill.pop(), 1)
    return substr


def substr_filler(substr, letters):
    """Given a substr with one or more '?' and a set of letters, generate
       all the possible substr using different letters."""
    if '?' not in substr:
        return [substr]
    num_subs = len([i for i in substr if i == '?'])
    fillers = itertools.product(letters, repeat=num_subs)
    ret_val = []
    for fill in fillers:
        candidate = fill_in(substr, list(fill))
        if len(set(candidate)) < len(letters):
            # discard impossible candidates
            continue
        ret_val.append(candidate)
    return ret_val


def required_instructions(my_line):
    """Number of required instructions for this line."""
    letters = {i for i in my_line if i.isalpha()}
    if len(letters) <= 1:
        return 1
    for wordlen in range(len(letters), len(my_line)):
        s = my_line[:wordlen]
        subs = substr_filler(s, letters)
        for sub in subs:
            if conform(sub, my_line):
                return len(sub)
    return len(my_line)


def part_1(lines):
    """Part 1."""
    return sum(required_instructions(line) for line in lines)


def part_2(lines):
    """Part 2."""
    return None


def main():
    """main"""
    lines = get_data(DATA)
    print(f'Part 1: {part_1(lines)}')
    # print(f'Part 2: {part_2(lines)}')


if __name__ == '__main__':
    main()
