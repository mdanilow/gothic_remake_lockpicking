import numpy as np
from collections import deque
import time

MAX_POS = 3

def do_move(state, move, connection_matrix):
    new_state = state + (1 if move > 0 else -1) * connection_matrix[int(abs(move) - 1)]

    return new_state


def get_legal_moves(state, connection_matrix, exclude=None):
    legal_moves = []
    for move_idx in range(len(connection_matrix)):
        possible_state_neg = do_move(state, -(move_idx + 1), connection_matrix)
        possible_state_pos = do_move(state, move_idx + 1, connection_matrix)
        if not any(abs(possible_state_neg) > MAX_POS):
            legal_moves.append(-(move_idx + 1))
        if not any(abs(possible_state_pos) > MAX_POS):
            legal_moves.append(move_idx + 1)
    
    return legal_moves


def solve(initial_state, connection_matrix):
    start = time.time()
    num_possible_states = 7 ** len(initial_state)
    visited = set()
    visited.add(str(initial_state))
    to_visit = deque([([0], initial_state)])

    while to_visit:
        node = to_visit.popleft()
        current_path = node[0]
        current_state = node[1]
        if all(current_state == 0):
            print("Took", time.time() - start, "seconds.")
            print("FOUND: negative = right, positive = left")
            for el in current_path:
                print(el)
            return current_path
        neighbours = [(m, do_move(current_state, m, connection_matrix)) for m in get_legal_moves(current_state, connection_matrix)]
        for n in neighbours:
            n_hash = str(n[1])
            if n_hash not in visited:
                visited.add(n_hash)
                to_visit.append((current_path + [n[0]], n[1]))
        print(len(visited), "/", num_possible_states)


connection_matrix = np.array([
    [1, 0, -1, 0, 0, -1],
    [0, 1, 0, 1, -1, -1],
    [0, 0, 1, 0, 1, -1],
    [0, 0, 0, 1, 0, 0],
    [0, -1, 0, 0, 1, 0],
    [0, -1, 0, 1, 0, 1]
])
state = np.array([3, 0, 2, 2, -2, -2])
solution = solve(state, connection_matrix)



