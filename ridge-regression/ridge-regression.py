import numpy as np

def ridge_regression(X: list, y: list, lam: float) -> list:
    """
    Returns the ridge-regression weight vector.
    """
    X = np.array(X)
    y = np.array(y)
    A = (X.T)@X + lam*np.eye(X.shape[1])
    w = np.linalg.inv(A)
    w = w@(X.T)@y
    return w