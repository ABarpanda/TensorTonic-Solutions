import math

def helper(row, col, size, sigma):
    center = size//2
    x = abs(col - center)
    y = abs(row - center)
    dist = x**2 + y**2
    inner = -dist/(2*sigma*sigma)
    return math.exp(inner)

def gaussian_kernel(size: int, sigma: float) -> list:
    """
    Returns a square two-dimensional list.
    """
    arr = [[0]*size for _ in range(size)]
    sum_=0
    for r in range(size):
        for c in range(size):
            arr[r][c] = helper(r,c,size,sigma)
            sum_+=arr[r][c]
    for r in range(size):
        for c in range(size):
            arr[r][c] /= sum_
    return arr