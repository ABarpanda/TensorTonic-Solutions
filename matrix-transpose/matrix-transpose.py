import numpy as np

def matrix_transpose(A: list) -> np.ndarray:
    """
    Returns the transposed matrix as a NumPy array.
    """
    rows, cols = len(A), len(A[0])
    B = [[0] * rows for _ in range(cols)]
    for r in range(rows):
        for c in range(cols):
            B[c][r] = A[r][c]
    return B