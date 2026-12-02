# 8-Puzzle using Depth First Search (DFS)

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

def dfs(start, goal):
    # Iterative stack avoids Python recursion-depth errors.
    stack = [(start, [])]
    visited = {start}
    while stack:
        state, path = stack.pop()
        if state == goal:
            return path
        for next_state, move in reversed(neighbors(state)):
            if next_state not in visited:
                visited.add(next_state)
                stack.append((next_state, path + [move]))
    return None

def show(state):
    for i in range(0, 9, 3):
        print(" ".join(state[i:i+3]))
    print()

initial = "123406758"
goal = "123456780"

if len(initial) != 9 or sorted(initial) != list("012345678"):
    print("Invalid puzzle: enter each digit 0-8 exactly once.")
elif not solvable(initial):
    print("This puzzle is unsolvable.")
else:
    solution = dfs(initial, goal)
    if solution is None:
        print("No solution found.")
    else:
        print("Moves:", " -> ".join(solution) if solution else "Already solved")
        print("Number of moves:", len(solution))
        state = initial
        print("\nInitial state:")
        show(state)
        for move in solution:
            next_states = dict((name, s) for s, name in neighbors(state))
            state = next_states[move]
            print("Move:", move)
            show(state)
