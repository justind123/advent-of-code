from pathlib import Path
from collections import deque

INPUT = Path(__file__).parent / 'input.txt'

def read_lines(filename):
    file = open(filename)
    lines = file.read().splitlines()
    return lines

def part1():
    lines = read_lines(INPUT)
    graph = buildGraph(lines)
    corners = getCorners(graph)
    dists = [bfs(graph, c) for c in corners]
    width = len(graph) ** .5
    target = width - 1
    for node in graph:
        if all(d[node] == target for d in dists):
            print(node)
            return

def getCorners(graph):
    corners = []
    for node, adjs in graph.items():
        if len(adjs) == 2:
            corners.append(node)

    return corners

def bfs(graph, start):
    dist = {start: 0}
    queue = deque([start])
    while queue:
        node = queue.popleft()
        for nxt in graph[node]:
            if nxt not in dist:
                dist[nxt] = dist[node] + 1
                queue.append(nxt)
    return dist

def buildGraph(lines):
    graph = {}

    for line in lines:
        connections = line.split('-')
        node = connections[0]
        connections = connections[1].split(',')

        if node not in graph:
            graph[node] = [connection for connection in connections]
        else:
            graph[node] += [connection for connection in connections]

        for connection in connections:
            if connection not in graph:
                graph[connection] = [node]
            else:
                graph[connection] += [node]

    return graph


ORIENTATIONS = [
    (1, 0, 0, 1), (0, -1, 1, 0), (-1, 0, 0, -1), (0, 1, -1, 0),   # rotations
    (1, 0, 0, -1), (-1, 0, 0, 1), (0, 1, 1, 0), (0, -1, -1, 0),   # flips
]

ANCHORS = {'1': (47, 30), '2': (29, 59), '3': (56, 35)}


def part2():
    lines = read_lines(INPUT)
    graph = buildGraph(lines)
    width = int(len(graph) ** .5)

    # Corner A is (0, 0); corner B is the neighboring corner at (0, width - 1).
    corners = getCorners(graph)
    distA = bfs(graph, corners[0])
    cornerB = next(c for c in corners if distA[c] == width - 1)
    distB = bfs(graph, cornerB)

    def gridPos(node):
        col = (distA[node] - distB[node] + width - 1) // 2
        row = distA[node] - col
        return (row, col)

    def transform(pos, orientation, offset):
        a, b, c, d = orientation
        row, col = pos
        return (a * row + b * col + offset[0], c * row + d * col + offset[1])

    for orientation in ORIENTATIONS:
        # Line up light 1, then check that lights 2 and 3 also land correctly.
        moved = transform(gridPos('1'), orientation, (0, 0))
        offset = (ANCHORS['1'][0] - moved[0], ANCHORS['1'][1] - moved[1])

        if all(transform(gridPos(light), orientation, offset) == coords
               for light, coords in ANCHORS.items()):
            x, y = transform(gridPos('2026'), orientation, offset)
            print(f'{x},{y}')
            return


def main():
    part1()
    part2()

if __name__ == '__main__':
    main()