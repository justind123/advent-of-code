from pathlib import Path

INPUT = Path(__file__).parent / 'input.txt'


def read_lines(filename):
    file = open(filename)
    lines = file.read().splitlines()
    return lines

def tree_positions(lines):
    return {(row, col)
            for row, line in enumerate(lines)
            for col, ch in enumerate(line)
            if ch == '#'}

def part1():
    lines = read_lines(INPUT)
    rows = len(lines)
    cols = len(lines[0])
    squares = 0

    for row in range(rows):
        for col in range(cols):
            delta = 1
            while col + delta < cols and row + delta < rows:
                if lines[row][col] == '#' and lines[row][col + delta] == '#' and \
                    lines[row + delta][col] == '#' and lines[row + delta][col + delta] == '#':
                    squares += 1

                delta += 1

    print(squares)

def part2():
    lines = read_lines(INPUT)
    trees = tree_positions(lines)
    tree_list = list(trees)
    found = 0

    for ar, ac in tree_list:
        for br, bc in tree_list:
            if (ar, ac) == (br, bc):
                continue
            dr, dc = br - ar, bc - ac
            # rotate (dr, dc) by 90 degrees -> (dc, -dr)
            if (br + dc, bc - dr) in trees and (ar + dc, ac - dr) in trees:
                found += 1

    print(found//4)



if __name__ == '__main__':
    part1()
    part2()
