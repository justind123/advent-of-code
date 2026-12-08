from pathlib import Path

INPUT = Path(__file__).parent / 'input.txt'

import math

from collections import Counter


def read_lines(filename):
    file = open(filename)
    lines = file.readlines()
    return lines

def part1():
    lines = read_lines(INPUT)
    counts = Counter()

    for line in lines:
        line = int(line.strip())
        counts[line] += 1

    most_common = counts.most_common(3)
    prod = 1
    for count in most_common:
        prod *= count[0]

    print(prod)

def part2():
    lines = read_lines(INPUT)
    counts = Counter()

    for line in lines:
        line = int(line.strip())
        counts[line] += 1

    most_common = counts.most_common()

    prod = 1
    for count in most_common[-3:]:
        prod *= count[0]

    print(prod)

if __name__ == '__main__':
    part1()
    part2()
