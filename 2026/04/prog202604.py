#!/usr/bin/python3
# file created 2026-Dec-16 16:40
"""https://adventofcode.com/2026/day/4

I genuinely did not have a clue when I looked at the problem. I thought there
would be some clever solution involving co-prime list indexes, but I couldn't
see it. So for part 1, I solved it using brute force.

I knew that the substring would require all the letters that were present in
the larger string; so there was a minimum size to start with. Then I generated
every possible substring of size 1, 2, 3, etc. and checked whether it could
generate the target string. This worked for small target strings.

For part 2, brute force wouldn't even work on the example. I did come up with
this algorithm:

* Create a dictionary of the indexes of every letter. The keys are the letters,
  and the values are a list of indexes.
* The smallest possible answer N is the number of letters. The largest possible
  answer N is the length of the string.
* For every possible N, starting at the smallest, apply lambda x: x % n to
  every element in the list of indexes of every letter in the dictionary of
  indexes. Eliminate duplicates. If every letter has a unique set of modded
  indexes, and those sets don't overlap, that is the N we are seeking.

Why this works: Say the substring is length 16. All the letters (say A, B, C)
will appear in the substring at least once. Every occurrence of A past the
substring will be at the same index it appears in the substring, mod 16. No
two letters can occupy the same spot in the substring. If two letters need to
occupy the same spot, then N is not the answer.
"""
import itertools
from collections import defaultdict
from functools import reduce

DATA = 'data202604.txt'
# DATA = 'testdata202604.txt'

"""========= Part 1 with brute force =========="""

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


"""========= Part 2 with mod and unique sets =========="""

def makes_uniq_sets(n, letter_sets):
    """Returns True if l%n applied to every l in every set letter_set results
       in non-overlapping sets."""
    assert len(letter_sets) > 0

    sets = []
    for s in letter_sets:
        sub_set = set(i % n for i in s)
        sets.append(sub_set)

    total_items = sum(len(s) for s in sets)
    uniq_items = len(reduce(set.union, sets, set()))

    return total_items == uniq_items


def num_uniq_sets(my_str):
    """Min n for which every letter index in my_str mod n is uniq across
       all the letters."""
    letters = set(c for c in my_str if c.isalpha())
    if len(letters) < 2:
        return 1

    letter_index = defaultdict(list)
    for idx, l in enumerate(my_str):
        if l.isalpha():
            letter_index[l].append(idx)

    for n in range(2, len(my_str)):
        if makes_uniq_sets(n, letter_index.values()):
            return n

    return len(my_str)


def part_1(lines):
    """Part 1."""
    return sum(required_instructions(line) for line in lines)


def part_2(lines):
    """Part 2."""
    bigline = ''.join(lines)
    return num_uniq_sets(bigline)


def main():
    """main"""
    lines = get_data(DATA)
    print(f'Part 1: {part_1(lines)}')
    print(f'Part 2: {part_2(lines)}')


if __name__ == '__main__':
    main()
