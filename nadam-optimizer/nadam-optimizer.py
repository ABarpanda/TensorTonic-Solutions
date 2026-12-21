import numpy as np

def nadam_step(w: list, m: list, v: list, grad: list, lr: float = 0.002, beta1: float = 0.9, beta2: float = 0.999, eps: float = 1e-8) -> dict:
    """
    Returns a dictionary with new_w, new_m, and new_v.
    """
    w = np.asarray(w)
    m = np.asarray(m)
    v = np.asarray(v)
    g = np.asarray(grad)
    ans = {
        "new_w": [], 
        "new_m": [], 
        "new_v": []
    }
    m = beta1*m + (1-beta1)*g
    v = beta2*v + (1-beta2)*(g**2)
    ans["new_m"] = m
    ans["new_v"] = v
    m_tilda = beta1*m + (1-beta1)*g
    ans["new_w"] = w - lr* (m_tilda/(np.sqrt(v)+eps))
    return ans