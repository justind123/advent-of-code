from pathlib import Path
from collections import defaultdict

INF = float('inf')

INPUT = Path(__file__).parent / 'input.txt'

def read_lines(filename):
    file = open(filename)
    lines = file.read().splitlines()
    return lines

def part1():
    lines = read_lines(INPUT)

    print(runProgram(lines, 2026))

def runProgram(lines, acc):
    namespace = {'acc': acc}
    for line in lines:
        if ' if ' in line:
            line += ' else acc'
        exec(line, namespace)
        
    return namespace['acc']


def parseInstruction(line):
    # 'acc = acc + X if acc < Y'  or  'acc = X - acc if acc > Y'  (condition optional)
    tokens = line.split(' ')

    if tokens[2] == 'acc':
        kind, x = 'add', int(tokens[4])
    else:
        kind, x = 'flip', int(tokens[2])

    # Values the instruction applies to, as a half-open range [lo, hi)
    if 'if' not in tokens:
        condition = (-INF, INF)
    elif tokens[-2] == '<':
        condition = (-INF, int(tokens[-1]))
    else:
        condition = (int(tokens[-1]) + 1, INF)

    return kind, x, condition

def applyToRange(kind, x, lo, hi):
    if kind == 'add':
        return lo + x, hi + x
    # x - acc reverses the range: [lo, hi) becomes [x - hi + 1, x - lo + 1)
    return x - hi + 1, x - lo + 1

def mergeRanges(ranges):
    # Overlapping ranges add their counts together: sweep over the start/end points
    changes = defaultdict(int)
    for lo, hi, count in ranges:
        changes[lo] += count
        changes[hi] -= count

    merged = []
    count = 0
    points = sorted(changes)
    for start, end in zip(points, points[1:]):
        count += changes[start]
        if count == 0:
            continue
        if merged and merged[-1][1] == start and merged[-1][2] == count:
            merged[-1] = (merged[-1][0], end, count)
        else:
            merged.append((start, end, count))

    return merged

def part2():
    lines = read_lines(INPUT)

    # Each range [lo, hi) holds `count` = how many starting location IDs end up at each value in it
    ranges = [(-INF, INF, 1)]
    for line in lines:
        kind, x, (condLo, condHi) = parseInstruction(line)

        newRanges = []
        for lo, hi, count in ranges:
            # Split into the part the condition matches and the parts it doesn't
            matchLo, matchHi = max(lo, condLo), min(hi, condHi)
            if matchLo >= matchHi:
                newRanges.append((lo, hi, count))
                continue

            newLo, newHi = applyToRange(kind, x, matchLo, matchHi)
            newRanges.append((newLo, newHi, count))
            if lo < matchLo:
                newRanges.append((lo, matchLo, count))
            if matchHi < hi:
                newRanges.append((matchHi, hi, count))

        ranges = mergeRanges(newRanges)

    total = 0
    for lo, hi, count in ranges:
        if lo <= 2026 < hi:
            total += count

    print(total)

def main():
    part1()
    part2()

if __name__ == '__main__':
    main()