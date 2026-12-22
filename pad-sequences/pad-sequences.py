import numpy as np

def pad_sequences(seqs: list, pad_value: int = 0, max_len: int | None = None) -> np.ndarray:
    """
    Returns: np.ndarray of shape (N, L) where:
      N = len(seqs)
      L = max_len if provided else max(len(seq) for seq in seqs) or 0
    """
    ans = []
    if len(seqs)==0:
        return np.empty((0, 0), dtype=int)
    max_seq_len = max([len(seq) for seq in seqs])
    for seq in seqs:
        l = len(seq)
        if max_len:
            if l<=max_len:
                ans.append(seq+[pad_value]*(max_len-l))
            else:
                ans.append(seq[:max_len])
        else:
            ans.append(seq+[pad_value]*(max_seq_len-l))
    return ans
    
        