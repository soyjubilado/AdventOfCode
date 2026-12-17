#!/usr/bin/env python3
"""Unit tests for prog202604."""

from h_test import h_test
from prog202604 import conform, required_instructions


def test_conform():
    """Unit tests for conform()"""
    cases = [[['v', '?rv'], False],
             [['vr', '?rv'], True],
             [['rg', 'rgbrgbrgbr'], False],
             [['rgb', 'rgbrgbrgbr'], True],
             [['ovy', 'o??v???y'], False],
             [['ovyvo', 'o??v???y'], True],
            ]
    h_test(cases, conform, unpack=True)


def test_required_instructions():
    """Unit tests for required_instructions()"""
    cases = [['rgbrgbrgbr', 3],
             ['?rv', 2],
             ['o??v???y', 5],
             ['??bg?v??', 4],
             ['??b?????', 1],
             ['???', 1],
            ]
    h_test(cases, required_instructions)


if __name__ == '__main__':
    test_conform()
    test_required_instructions()
