from pathlib import Path

INPUT = Path(__file__).parent / 'input.txt'

SHAPES = {
    '|': {'up', 'down'},
    '-': {'left', 'right'},
    'F': {'down', 'right'},
    '7': {'down', 'left'},
    'L': {'up', 'right'},
    'J': {'up', 'left'},
}

COST = {'|': 2, '-': 3, 'F': 5, '7': 7, 'L': 11, 'J': 13}

DIRECTIONS = {
    'up':    (-1, 0, 'down'),
    'down':  (1, 0, 'up'),
    'left':  (0, -1, 'right'),
    'right': (0, 1, 'left'),
}

def read_lines(filename):
    file = open(filename)
    lines = file.read().splitlines()
    return lines

def part1():
    lines = read_lines(INPUT)
    board = buildBoard(lines)
    print(printTime(board))

def printTime(board):
    total = 0
    for r in range(len(board)):
        for c in range(len(board[r])):
            if board[r][c] in COST:
                total += COST[board[r][c]] * (1 + r + 1000 * c)
    return total

def buildBoard(lines):
    board = [list(row) for row in lines]

    changed = True
    while changed:
        changed = False
        for r in range(len(board)):
            for c in range(len(board[r])):
                if board[r][c] != '.':
                    continue
                possible = possibleShapes(board, r, c)
                if len(possible) == 1:
                    board[r][c] = possible[0]
                    changed = True

    return board

def connectedNeighbors(board, r, c):
    result = {}
    for direction, (dr, dc, back) in DIRECTIONS.items():
        nr, nc = r + dr, c + dc
        if not (0 <= nr < len(board) and 0 <= nc < len(board[nr])):
            result[direction] = False
        elif board[nr][nc] == '#':
            result[direction] = False
        elif board[nr][nc] == '.':
            result[direction] = None
        else:
            result[direction] = back in SHAPES[board[nr][nc]]
    return result

def possibleShapes(board, r, c):
    neighbors = connectedNeighbors(board, r, c)
    possible = []
    for shape, connects in SHAPES.items():
        if all(state is None or state == (direction in connects)
               for direction, state in neighbors.items()):
            possible.append(shape)
    return possible

def part2():
    lines = read_lines(INPUT)
    neighbors = buildNeighbors(lines)

    state = {'edges': {}, 'pathEnd': {}, 'onCount': 0}
    for cell in neighbors:
        state['pathEnd'][cell] = cell

    queue = list(neighbors)
    for (r, c) in neighbors:
        tile = lines[r][c]
        if tile in SHAPES:
            for neighbor, direction in neighbors[(r, c)]:
                setEdge(state, neighbors, (r, c), neighbor, direction in SHAPES[tile], queue)
    propagate(state, neighbors, queue)

    solved = dfs(state, neighbors)
    board = buildLoopBoard(lines, solved, neighbors)
    print(printTime(board))

def buildNeighbors(lines):
    neighbors = {}
    for r in range(len(lines)):
        for c in range(len(lines[r])):
            if lines[r][c] == '#':
                continue
            neighbors[(r, c)] = []
            for direction, (dr, dc, _) in DIRECTIONS.items():
                nr, nc = r + dr, c + dc
                if 0 <= nr < len(lines) and 0 <= nc < len(lines[nr]) and lines[nr][nc] != '#':
                    neighbors[(r, c)].append(((nr, nc), direction))
    return neighbors

def edgeKey(a, b):
    if a < b:
        return (a, b)
    return (b, a)

def copyState(state):
    return {
        'edges': dict(state['edges']),
        'pathEnd': dict(state['pathEnd']),
        'onCount': state['onCount'],
    }

def setEdge(state, neighbors, a, b, on, queue):
    edges = state['edges']
    pathEnd = state['pathEnd']

    key = edgeKey(a, b)
    if key in edges:
        return edges[key] == on

    edges[key] = on
    queue.append(a)
    queue.append(b)
    if not on:
        return True

    state['onCount'] += 1
    endA = pathEnd[a]
    endB = pathEnd[b]
    if endA == b:
        return state['onCount'] == len(neighbors)

    pathEnd[endA] = endB
    pathEnd[endB] = endA

    if state['onCount'] + 1 == len(neighbors):
        return True
    if edgeKey(endA, endB) in edges:
        return True
    for neighbor, _ in neighbors[endA]:
        if neighbor == endB:
            return setEdge(state, neighbors, endA, endB, False, queue)
    return True

def propagate(state, neighbors, queue):
    edges = state['edges']
    while queue:
        cell = queue.pop()

        on = []
        unknown = []
        for neighbor, _ in neighbors[cell]:
            key = edgeKey(cell, neighbor)
            if key not in edges:
                unknown.append(neighbor)
            elif edges[key]:
                on.append(neighbor)

        if len(on) > 2 or len(on) + len(unknown) < 2:
            return False

        if len(on) == 2:
            for neighbor in unknown:
                if not setEdge(state, neighbors, cell, neighbor, False, queue):
                    return False
        elif len(on) + len(unknown) == 2:
            for neighbor in unknown:
                if not setEdge(state, neighbors, cell, neighbor, True, queue):
                    return False
    return True

def findUnknownEdge(state, neighbors):
    for cell in neighbors:
        for neighbor, _ in neighbors[cell]:
            if edgeKey(cell, neighbor) not in state['edges']:
                return (cell, neighbor)
    return None

def dfs(state, neighbors):
    stack = [state]
    while stack:
        state = stack.pop()
        edge = findUnknownEdge(state, neighbors)
        if edge is None:
            return state

        for on in [False, True]:
            attempt = copyState(state)
            queue = []
            if setEdge(attempt, neighbors, edge[0], edge[1], on, queue) and propagate(attempt, neighbors, queue):
                stack.append(attempt)
    return None

def buildLoopBoard(lines, state, neighbors):
    board = [list(row) for row in lines]
    for (r, c) in neighbors:
        connects = set()
        for neighbor, direction in neighbors[(r, c)]:
            if state['edges'][edgeKey((r, c), neighbor)]:
                connects.add(direction)

        for shape, directions in SHAPES.items():
            if directions == connects:
                board[r][c] = shape
    return board

def main():
    part1()
    part2()

if __name__ == '__main__':
    main()
