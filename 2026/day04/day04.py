from pathlib import Path

INPUT = Path(__file__).parent / 'input.txt'

def read_lines(filename):
    file = open(filename)
    lines = file.read().splitlines()
    return lines

def part1():
    lines = read_lines(INPUT)

    total = 0
    for line in lines:
        for p in range(1, len(line) + 1):
            if period_works(line, p):
                total += p
                break

    print(total)

def period_works(line, p):
    for r in range(p):
        seen = None
        for k in range(r, len(line), p):
            c = line[k]
            if c == '?':
                continue
            if seen is None:
                seen = c
            elif c != seen:
                return False
            
    return True


def part2():
    line = ''.join(read_lines(INPUT))

    for p in range(1, len(line) + 1):
        if period_works(line, p):
            print(p)
            break

if __name__ == '__main__':
    part1()
    part2()