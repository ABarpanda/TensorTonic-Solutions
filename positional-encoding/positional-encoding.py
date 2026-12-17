import numpy as np
import math

def positional_encoding(seq_len: int, d_model: int, base: float = 10000.0) -> np.ndarray:
    """
    Returns a NumPy array of shape (seq_len, d_model).
    """
    arr = []
    for pos in range(seq_len):
        temp = []
        for index in range(d_model):
            if index%2==0:
                temp.append(math.sin(pos/(base**(index/d_model))))
            else:
                temp.append(math.cos(pos/(base**((index-1)/d_model))))
        arr.append(temp)
    return arr
    
    