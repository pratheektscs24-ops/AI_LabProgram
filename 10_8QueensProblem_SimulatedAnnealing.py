# 8-Queens Problem using Simulated Annealing
import math
import random

N = 8

def calculate_cost(state):
    conflicts = 0
    for i in range(N):
        for j in range(i + 1, N):
            if state[i] == state[j] or abs(state[i] - state[j]) == abs(i - j):
                conflicts += 1
    return conflicts

def get_neighbor(state):
    next_state = state.copy()
    col = random.randrange(N)
    new_row = random.randrange(N)
    while new_row == next_state[col]:
        new_row = random.randrange(N)
    next_state[col] = new_row
    return next_state

def simulated_annealing(max_restarts=100):
    best_overall = None
    best_cost = float("inf")

    for restart in range(max_restarts):
        current = [random.randrange(N) for _ in range(N)]
        current_cost = calculate_cost(current)
        temperature = 10.0

        while temperature > 0.001 and current_cost != 0:
            candidate = get_neighbor(current)
            candidate_cost = calculate_cost(candidate)
            delta = candidate_cost - current_cost

            if delta < 0 or random.random() < math.exp(-delta / temperature):
                current = candidate
                current_cost = candidate_cost

            if current_cost < best_cost:
                best_overall = current.copy()
                best_cost = current_cost

            temperature *= 0.995

        if current_cost == 0:
            return current

    return best_overall

solution = simulated_annealing()
print("Final Board:", solution)
print("Number of conflicts:", calculate_cost(solution))
if calculate_cost(solution) == 0:
    print("Solution Found!")
else:
    print("No solution found within restart limit. Run again.")
