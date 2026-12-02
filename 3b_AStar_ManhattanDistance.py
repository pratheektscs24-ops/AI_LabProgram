# A* Search for 8-Puzzle using Manhattan Distance Heuristic
import heapq

GOAL = (1, 2, 3, 4, 5, 6, 7, 8, 0)
GOAL_POS = {tile: divmod(i, 3) for i, tile in enumerate(GOAL)}

def solvable(state):
    values = [x for x in state if x != 0]
    inversions = sum(
        values[i] > values[j]
        for i in range(len(values))
        for j in range(i + 1, len(values))
    )
    return inversions % 2 == 0

def heuristic(state):
    distance = 0
    for i, tile in enumerate(state):
        if tile != 0:
            row, col = divmod(i, 3)
            goal_row, goal_col = GOAL_POS[tile]
            distance += abs(row - goal_row) + abs(col - goal_col)
    return distance

def neighbors(state):
    zero = state.index(0)
    row, col = divmod(zero, 3)
    for dr, dc, move in [(-1, 0, "Up"), (1, 0, "Down"),
                         (0, -1, "Left"), (0, 1, "Right")]:
        nr, nc = row + dr, col + dc
        if 0 <= nr < 3 and 0 <= nc < 3:
            pos = nr * 3 + nc
            board = list(state)
            board[zero], board[pos] = board[pos], board[zero]
            yield tuple(board), move

def a_star(start):
    queue = [(heuristic(start), 0, start)]
    best_g = {start: 0}
    parent = {start: (None, None)}

    while queue:
        f, g, state = heapq.heappop(queue)
        if g != best_g[state]:
            continue
        if state == GOAL:
            path = []
            while parent[state][0] is not None:
                previous, move = parent[state]
                path.append((state, move, best_g[state], heuristic(state)))
                state = previous
            path.reverse()
            return path

        for nxt, move in neighbors(state):
            new_g = g + 1
            if new_g < best_g.get(nxt, float("inf")):
                best_g[nxt] = new_g
                parent[nxt] = (state, move)
                heapq.heappush(queue, (new_g + heuristic(nxt), new_g, nxt))
    return None

start = (1, 2, 3, 0, 4, 6, 7, 5, 8)

if not solvable(start):
    print("This puzzle is unsolvable.")
else:
    path = a_star(start)
    if path is None:
        print("No solution found.")
    else:
        print("A* using Manhattan Distance")
        print("Initial state:", start)
        for step, (state, move, g, h) in enumerate(path, 1):
            print("\nStep:", step, "Move:", move)
            print("g(n) =", g, "h(n) =", h, "f(n) =", g + h)
            for i in range(0, 9, 3):
                print(state[i:i+3])
        print("\nTotal moves:", len(path))
