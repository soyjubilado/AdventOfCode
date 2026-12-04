#!/usr/bin/python3
# file created 2026-Dec-03 11:20
"""https://adventofcode.com/2026/day/3"""

DATA = 'data202603.txt'
# DATA = 'testdata202603.txt'


def miny_maxy(coords):
    """Return min_y, max_y"""
    y_all = [y for x, y in coords]
    return min(y_all), max(y_all)


def gen_coords(lines):
    """Return a set of coordinates."""
    grid = set()
    for y, line in enumerate(lines):
        for x, char in enumerate(line):
            if char == '#':
                grid.add((x, y))
    return grid


def get_data(datafile):
    """Read input into a list of lines."""
    with open(datafile, mode='r', encoding='utf-8') as fh:
        lines = [i.strip() for i in fh]
    return lines


def makes_squares(row_item, whole_row, coords):
    """For part 1, given a coordinate, its row, and all the coordinates,
       determine how many squares can be made with the coordinate and the
       other points in its row.
    """
    num_squares = 0
    item_idx = whole_row.index(row_item)
    rest_of_row = whole_row[item_idx + 1:]
    for i in rest_of_row:
        distance = i[0] - row_item[0]
        below = (row_item[0], row_item[1] + distance)
        corner = (row_item[0] + distance, row_item[1] + distance)
        if below in coords and corner in coords:
            num_squares += 1
    return num_squares


def make_2_squares(coord1, coord2, all_coords):
    """Given two coordinates, calculate the two pairs of coordinates
       needed to complete the two squares that include the line segment
       between these two points. If squares can be made, return a set of
       tuples representing those squares.
    """
    squares_to_add = set()
    x, y = coord1
    m, n = coord2
    a, b = m - x, n - y

    corner1 = (x + b, y - a)
    opposite1 = (m + b, n - a)

    corner2 = (x - b, y + a)
    opposite2 = (m - b, n + a)

    if corner1 in all_coords and opposite1 in all_coords:
        this_square = tuple(sorted([coord1, coord2, corner1, opposite1]))
        squares_to_add.add(this_square)
    if corner2 in all_coords and opposite2 in all_coords:
        this_square = tuple(sorted([coord1, coord2, corner2, opposite2]))
        squares_to_add.add(this_square)
    return squares_to_add


def part_1(coords):
    """Part 1."""
    total_squares = 0
    min_y, max_y = miny_maxy(coords)
    for row in range(min_y, max_y + 1):
        whole_row = sorted([c for c in coords if c[1] == row])
        for ri in whole_row:
            total_squares += makes_squares(ri, whole_row, coords)
    return total_squares


def part_2(coordinates):
    """Part 2."""
    total_squares = 0
    coords = coordinates.copy()
    points = coordinates.copy()
    for p in points:
        squares_with_p = set()
        coords.remove(p)
        for c in coords:
            squares_with_p = squares_with_p.union(make_2_squares(p, c, coords))
        total_squares += len(squares_with_p)
    return total_squares


def main():
    """main"""
    coords = gen_coords(get_data(DATA))
    print(f'Part 1: {part_1(coords)}')
    print(f'Part 2: {part_2(coords)}')


if __name__ == '__main__':
    main()
