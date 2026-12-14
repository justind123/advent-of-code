from pathlib import Path
from collections import deque
import heapq

INF = float('inf')

INPUT = Path(__file__).parent / 'input.txt'

DIRECTIONS = [(-1, 0), (0, 1), (1, 0), (0, -1)]

DOORS = ['N', 'E', 'S', 'W']

EXPANSIONS = 8

def read_lines(filename):
    file = open(filename)
    lines = file.read()
    return lines

def parseRooms(lines):
    # Each room: 'Room "X":', a blank line, the recursive grid, a blank line, the mundane grid
    recursive = {}
    mundane = {}
    for block in lines.strip().split('Room "')[1:]:
        name = block[0]
        parts = block.strip().split('\n\n')
        recursive[name] = parts[1].split('\n')
        mundane[name] = parts[2].split('\n')

    return recursive, mundane

def doorCells(n):
    # Every mundane room has one opening in the middle of each outer wall
    mid = n // 2
    return {'N': (0, mid), 'E': (mid, n - 1), 'S': (n - 1, mid), 'W': (mid, 0)}

def bfs(grid, r, c):
    n = len(grid)
    queue = deque([])
    queue.append(((r, c), 0))
    seen = {(r, c): 0}

    while queue:
        (r, c), dist = queue.popleft()

        for dr, dc in DIRECTIONS:
            nr = r + dr
            nc = c + dc
            if not (0 <= nr < n and 0 <= nc < n):
                continue
            if grid[nr][nc] == '#' or (nr, nc) in seen:
                continue
            seen[(nr, nc)] = dist + 1
            queue.append(((nr, nc), dist + 1))

    return seen

def mundaneDistances(grid):
    # Steps between each pair of doors inside a single mundane room (INF if not connected)
    doors = doorCells(len(grid))
    distances = {}
    for start in DOORS:
        seen = bfs(grid, *doors[start])
        for end in DOORS:
            distances[(start, end)] = seen.get(doors[end], INF)

    return distances

def expandDistances(template, subDistances):
    # The template is a grid of smaller blocks, and we already know the door-to-door
    # distances inside each of them (subDistances). Every template only has openings
    # at the middle of each edge, so the whole block also acts like a room with 4 doors.
    n = len(template)
    mid = n // 2
    outerDoors = {'N': (0, mid, 'N'), 'E': (mid, n - 1, 'E'), 'S': (n - 1, mid, 'S'), 'W': (mid, 0, 'W')}

    distances = {}
    for start in DOORS:
        best = dijkstra(template, subDistances, outerDoors[start])
        for end in DOORS:
            distances[(start, end)] = best.get(outerDoors[end], INF)

    return distances

def dijkstra(template, subDistances, start):
    # Nodes are (row, col, door): a door of one of the smaller blocks in the template
    n = len(template)
    heap = [(0, start)]
    best = {start: 0}

    while heap:
        dist, node = heapq.heappop(heap)
        if dist > best[node]:
            continue
        r, c, door = node

        neighbours = []

        # Walk through this block to one of its other doors
        inside = subDistances[template[r][c]]
        for other in DOORS:
            neighbours.append(((r, c, other), inside[(door, other)]))

        # Step through the door into the block next to it (always 1 step)
        if door == 'N' and r > 0:
            neighbours.append(((r - 1, c, 'S'), 1))
        if door == 'S' and r < n - 1:
            neighbours.append(((r + 1, c, 'N'), 1))
        if door == 'W' and c > 0:
            neighbours.append(((r, c - 1, 'E'), 1))
        if door == 'E' and c < n - 1:
            neighbours.append(((r, c + 1, 'W'), 1))

        for nextNode, cost in neighbours:
            newDist = dist + cost
            if newDist < best.get(nextNode, INF):
                best[nextNode] = newDist
                heapq.heappush(heap, (newDist, nextNode))

    return best

def solve(lines, expansions):
    recursive, mundane = parseRooms(lines)

    # Level 0: every room deployed in mundane mode
    distances = {}
    for name, grid in mundane.items():
        distances[name] = mundaneDistances(grid)

    # Level k: every room deployed in recursive mode, built out of level k - 1 blocks.
    # The starting T map is one level, plus one more for each recursive expansion.
    for _ in range(expansions + 1):
        newDistances = {}
        for name, template in recursive.items():
            newDistances[name] = expandDistances(template, distances)
        distances = newDistances

    # The only open cells on the left and right edges are the W and E doors
    return distances['T'][('W', 'E')]

def part1():
    lines = read_lines(INPUT)

    print(solve(lines, EXPANSIONS))

def part2():
    lines = read_lines(INPUT)

def main():
    part1()
    part2()

if __name__ == '__main__':
    main()
