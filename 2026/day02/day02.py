from pathlib import Path

INPUT = Path(__file__).parent / 'input.txt'

from collections import Counter

arrange = 'rvbgyo'

def read_lines(filename):
    file = open(filename)
    lines = file.readlines()
    return lines

def rearrange_program(program):
    counts = Counter()

    for instruction in program:
        counts[instruction] += 1

    new_program = ''
    for point in arrange:
        count = counts[point]
        new_program += point * count

    return new_program


def part1():
    waypoints = 'roygbvroygbv'
    distance = 0

    lines = read_lines(INPUT)
    program = lines[0].strip()

    pos = 0
    for instruction in program:
        new_pos = pos
        while True:
            new_pos += 1
            distance += 1
            if new_pos >= len(waypoints):
                new_pos = 0
            if waypoints[new_pos] == instruction:
                pos = new_pos
                break



    print(distance)


def part2():
    waypoints = 'roygbv'
    distance = 0

    lines = read_lines(INPUT)
    program = lines[0].strip()

    program = rearrange_program(program)

    pos = 0
    for instruction in program:
        new_pos = pos
        while True:
            new_pos += 1
            distance += 1
            if new_pos >= len(waypoints):
                new_pos = 0
            if waypoints[new_pos] == instruction:
                pos = new_pos
                break



    print(distance)


if __name__ == '__main__':
    part1()
    part2()
