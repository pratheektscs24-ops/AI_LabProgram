# 8-Puzzle using Iterative Deepening Search (IDS)

def solvable(state):
    values = [int(x) for x in state if x != "0"]
    inversions = sum(
        values[i] > values[j]
        for i in range(len(values))
        for j in range(i + 1, len(values))
    )
    return inversions % 2 == 0

def neighbors(state):
    zero = state.index("0")
    row, col = divmod(zero, 3)
    moves = [(-1, 0, "Up"), (1, 0, "Down"),
             (0, -1, "Left"), (0, 1, "Right")]
    result = []
    for dr, dc, name in moves:
        nr, nc = row + dr, col + dc
        if 0 <= nr < 3 and 0 <= nc < 3:
            pos = nr * 3 + nc
            board = list(state)
            board[zero], board[pos] = board[pos], board[zero]
            result.append(("".join(board), name))
    return result

def depth_limited(state, goal, limit, path, path_states):
    if state == goal:
        return path.copy()
    if len(path) == limit:
        return None

    for next_state, move in neighbors(state):
        if next_state not in path_states:
            path.append(move)
            path_states.add(next_state)
            result = depth_limited(
                next_state, goal, limit, path, path_states
            )
            if result is not None:
                return result
            path.pop()
            path_states.remove(next_state)
    return None

def ids(start, goal):
    for limit in range(32):  # 8-puzzle optimal solutions need at most 31 moves.
        print("Depth limit:", limit)
        result = depth_limited(start, goal, limit, [], {start})
        if result is not None:
            return result
    return None

initial = "123406758"
goal = "123456780"

if len(initial) != 9 or sorted(initial) != list("012345678"):
    print("Invalid puzzle: enter each digit 0-8 exactly once.")
elif not solvable(initial):
    print("This puzzle is unsolvable.")
else:
    solution = ids(initial, goal)
    if solution is None:
        print("No solution found within the depth limit.")
    else:
        print("\nSolution:", " -> ".join(solution) if solution else "Already solved")
        print("Number of moves:", len(solution))
