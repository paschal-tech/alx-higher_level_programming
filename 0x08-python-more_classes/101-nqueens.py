#!/usr/bin/python3
"""Solves the N queens problem using backtracking."""
import sys


def is_safe(queens, row, col):
    """Check if placing a queen at (row, col) is safe from earlier rows."""
    for prev_row, prev_col in queens:
        if prev_col == col:
            return False
        if abs(prev_row - row) == abs(prev_col - col):
            return False
        return True
def solve_nqueens(n, row=0, queens=None, solutions=None):
    """Find all non-attacking queen placements on an n x n board."""
    if queens is None:
        queens = []
    if solutions is None:
        solutions = []

    if row == n:
        solutions.append([list(pos) for pos in queens])
        return solutions

    for col in range(n):
        if is_safe(queens, row, col):
            queens.append([row, col])
            solve_nqueens(n, row + 1, queens, solutions)
            queens.pop()

    return solutions


def main():
    """Validate CLI arguments and print all N-queens solutions."""
    if len(sys.argv) != 2:
        print("Usage: nqueens N")
        sys.exit(1)

    try:
        n = int(sys.argv[1])
    except ValueError:
        print("N must be a number")
        sys.exit(1)

    if n < 4:
        print("N must be at least 4")
        sys.exit(1)

    for solution in solve_nqueens(n):
        print(solution)


    if __name__ == "__main__":
        main()
