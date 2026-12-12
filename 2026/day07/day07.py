from fractions import Fraction
from pathlib import Path

INPUT = Path(__file__).parent / 'input.txt'

def read_lines(filename):
    file = open(filename)
    lines = file.read().splitlines()
    return lines

def part1():
    lines = read_lines(INPUT)
    locations = buildLocations(lines)

    pos = resolve('SHOVEL', locations, {})
    print(pos)

def resolve(name, locations, solved):
    if name in solved:
        return solved[name]

    rule = locations[name]
    if rule[0] == 'at':
        pos = tuple(map(int, rule[1].split(',')))
    elif rule[0] == 'between':
        (ax, ay) = resolve(rule[1], locations, solved)
        (bx, by) = resolve(rule[3], locations, solved)
        pos = ((ax + bx) // 2, (ay + by) // 2)
    else:
        dx, dy = map(int, rule[0].split(','))
        x, y = resolve(rule[2], locations, solved)
        pos = (x + dx, y + dy)
    solved[name] = pos

    return pos

def buildLocations(lines):
    locations = {}

    for line in lines:
        line = line.split(' ')
        locations[line[0]] = line[2:]

    return locations

def buildEquations(lines):
    eqs = []  # (coeffs {name: c}, const_x, const_y)
    for line in lines:
        t = line.split(' ')
        if t[2] == 'at':
            x, y = map(int, t[3].split(','))
            eqs.append(({t[0]: 1}, x, y))
        elif t[2] == 'between':
            c = {t[0]: 2}
            c[t[3]] = c.get(t[3], 0) - 1
            c[t[5]] = c.get(t[5], 0) - 1
            eqs.append((c, 0, 0))
        else:
            dx, dy = map(int, t[2].split(','))
            c = {t[0]: 1}
            c[t[4]] = c.get(t[4], 0) - 1
            eqs.append((c, dx, dy))
    return eqs

def solve(eqs):
    """Reduced row echelon with sparse rows. pivots[name] = (coeffs, x, y)."""
    pivots = {}
    for c, x, y in eqs:
        c = {k: Fraction(v) for k, v in c.items() if v}
        x, y = Fraction(x), Fraction(y)
        # eliminate existing pivots from this row
        for p, (pc, px, py) in pivots.items():
            if p in c:
                f = c[p]
                for k, v in pc.items():
                    c[k] = c.get(k, 0) - f * v
                    if c[k] == 0:
                        del c[k]
                x, y = x - f * px, y - f * py
        if not c:
            continue  # redundant equation
        p = next(iter(c))
        f = c[p]
        c = {k: v / f for k, v in c.items()}
        x, y = x / f, y / f
        # eliminate the new pivot from existing rows
        for q, (qc, qx, qy) in pivots.items():
            if p in qc:
                g = qc[p]
                for k, v in c.items():
                    qc[k] = qc.get(k, 0) - g * v
                    if qc[k] == 0:
                        del qc[k]
                pivots[q] = (qc, qx - g * x, qy - g * y)
        pivots[p] = (c, x, y)
    return pivots

def part2():
    pivots = solve(buildEquations(read_lines(INPUT)))
    coeffs, x, y = pivots['X']
    assert len(coeffs) == 1, 'X is not fully determined'
    print((int(x), int(y)))

def main():
    part1()
    part2()

if __name__ == '__main__':
    main()