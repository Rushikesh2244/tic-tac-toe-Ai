"""
ai.py — Minimax Algorithm with Alpha-Beta Pruning
AI Player for Tic-Tac-Toe (unbeatable)
"""

HUMAN = "X"
AI    = "O"
EMPTY = ""


def get_empty_cells(board):
    return [(r, c) for r in range(3) for c in range(3) if board[r][c] == EMPTY]


def check_winner(board):
    """Returns 'X', 'O', 'draw', or None."""
    lines = [
        # rows
        [(0,0),(0,1),(0,2)], [(1,0),(1,1),(1,2)], [(2,0),(2,1),(2,2)],
        # cols
        [(0,0),(1,0),(2,0)], [(0,1),(1,1),(2,1)], [(0,2),(1,2),(2,2)],
        # diagonals
        [(0,0),(1,1),(2,2)], [(0,2),(1,1),(2,0)],
    ]
    for line in lines:
        vals = [board[r][c] for r, c in line]
        if vals[0] != EMPTY and vals[0] == vals[1] == vals[2]:
            return vals[0], line   # winner + winning line
    if not get_empty_cells(board):
        return "draw", []
    return None, []


def minimax(board, depth, is_maximizing, alpha, beta):
    """
    Minimax with Alpha-Beta Pruning.
    AI = maximizing player (O), Human = minimizing player (X).
    Returns score: +10 AI wins, -10 Human wins, 0 draw.
    """
    winner, _ = check_winner(board)
    if winner == AI:
        return 10 - depth
    if winner == HUMAN:
        return depth - 10
    if winner == "draw":
        return 0

    if is_maximizing:
        best = -1000
        for (r, c) in get_empty_cells(board):
            board[r][c] = AI
            score = minimax(board, depth + 1, False, alpha, beta)
            board[r][c] = EMPTY
            best = max(best, score)
            alpha = max(alpha, best)
            if beta <= alpha:
                break
        return best
    else:
        best = 1000
        for (r, c) in get_empty_cells(board):
            board[r][c] = HUMAN
            score = minimax(board, depth + 1, True, alpha, beta)
            board[r][c] = EMPTY
            best = min(best, score)
            beta = min(beta, best)
            if beta <= alpha:
                break
        return best


def best_move(board):
    """Returns (row, col) of the best move for AI."""
    best_score = -1000
    move = None
    for (r, c) in get_empty_cells(board):
        board[r][c] = AI
        score = minimax(board, 0, False, -1000, 1000)
        board[r][c] = EMPTY
        if score > best_score:
            best_score = score
            move = (r, c)
    return move
