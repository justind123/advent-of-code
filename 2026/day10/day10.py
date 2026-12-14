from pathlib import Path
from collections import deque
import heapq

INPUT = Path(__file__).parent / 'input.txt'

DIRECTIONS = [(-1, 0), (0, 1), (1, 0), (0, -1)]

def read_lines(filename):
    file = open(filename)
    lines = file.read()
    return lines

def parseRegions(lines):
    regions = lines.strip().split('\n\n')
    for i, region in enumerate(regions):
        regions[i] = region.split('\n')

    return regions

def part1():
    lines = read_lines(INPUT)
    regions = parseRegions(lines)

    product = 1
    for grid in regions:
        total = 0
        for r, row in enumerate(grid):
            for c, ch in enumerate(row):
                if ch == '@':
                    total += bfs(grid, r, c)
        product *= total

    print(product)

def solveRegion(grid):
    total = 0
    for r, row in enumerate(grid):
        for c, ch in enumerate(row):
            if ch == '@':
                total += bfs(grid, r, c)

    return total

def bfs(grid, r, c):
    queue = deque([])
    queue.append(((r, c), 0))
    seen = {(r, c)}

    while queue:
        (r, c), dist = queue.popleft()

        if grid[r][c] == 'S':
            return dist

        for dr, dc in DIRECTIONS:
            nr = r + dr
            nc = c + dc
            if grid[nr][nc] == '#' or (nr, nc) in seen:
                continue
            seen.add((nr, nc))
            queue.append(((nr, nc), dist + 1))

    return None


def part2():
    lines = read_lines(INPUT)
    regions = parseRegions(lines)

    product = 1
    for grid in regions:
        total = 0
        robots = []
        for r, row in enumerate(grid):
            for c, ch in enumerate(row):
                if ch == '@':
                    robots.append((r, c))

        product *= bfsAll(grid, robots)

    print(product)

def shelterDistances(grid):
    queue = deque([])
    distances = {}
    for r, row in enumerate(grid):
        for c, ch in enumerate(row):
            if ch == 'S':
                distances[(r, c)] = 0
                queue.append((r, c))

    while queue:
        r, c = queue.popleft()

        for dr, dc in DIRECTIONS:
            nr = r + dr
            nc = c + dc
            if grid[nr][nc] == '#' or (nr, nc) in distances:
                continue
            distances[(nr, nc)] = distances[(r, c)] + 1
            queue.append((nr, nc))

    return distances

def estimate(distances, robots):
    farthest = 0

    for robot in robots:
        farthest = max(farthest, distances[robot])

    return farthest

def bfsAll(grid, robots):
    distances = shelterDistances(grid)
    robots = tuple(robots)
    queue = []
    heapq.heappush(queue, (estimate(distances, robots), 0, robots))
    seen = {robots: 0}

    while queue:
        _, dist, robots = heapq.heappop(queue)

        if dist > seen[robots]:
            continue

        if allSheltered(grid, robots):
            return dist

        for dr, dc in DIRECTIONS:
            newRobots = []
            for r, c in robots:
                nr = r + dr
                nc = c + dc
                if grid[nr][nc] == '#':
                    newRobots.append((r, c))
                else:
                    newRobots.append((nr, nc))

            newRobots = tuple(newRobots)
            if newRobots in seen and seen[newRobots] <= dist + 1:
                continue
            seen[newRobots] = dist + 1
            heapq.heappush(queue, (dist + 1 + estimate(distances, newRobots), dist + 1, newRobots))

    return None

def allSheltered(grid, robots):
    sheltered = True

    for r, c in robots:
        if grid[r][c] != 'S':
            return False

    return sheltered

def main():
    part1()
    part2()

if __name__ == '__main__':
    main()