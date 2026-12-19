def average_pooling_2d(X: list, pool_size: int) -> list:
    """
    Returns non-overlapping average-pooled windows.
    """
    in_rows, in_cols = len(X), len(X[0])
    out_rows = in_rows//pool_size
    out_cols = in_cols//pool_size
    out = [[0]*out_cols for _ in range(out_rows)]
    for i in range(out_rows):
        for j in range(out_cols):
            sum_ = 0
            for a in range(pool_size):
                for b in range(pool_size):
                    sum_+=X[i*pool_size+a][j*pool_size+b]
            out[i][j] = sum_/(pool_size**2)
    return out