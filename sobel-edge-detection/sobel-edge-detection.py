import math
import numpy as np

def gx(kx, P):
    out = [[0]*(len(P[0])-2) for _ in range(len(P)-2)]
    for i in range(len(out)):
        for j in range(len(out[0])):
            sum_ = 0
            for a in range(3):
                for b in range(3):
                    try:
                        sum_ += kx[a][b]*P[i+a][j+b]
                    except: pass
            out[i][j] = sum_
    return out

def gy(ky, P):
    out = [[0]*(len(P[0])-2) for _ in range(len(P)-2)]
    for i in range(len(out)):
        for j in range(len(out[0])):
            sum_ = 0
            for a in range(3):
                for b in range(3):
                    try:
                        sum_ += ky[a][b]*P[i+a][j+b]
                    except: pass
            out[i][j] = sum_
    return out

def sobel_edges(image: list) -> list:
    """
    Returns the zero-padded Sobel gradient magnitude at every pixel.
    """
    k_x = [[-1,0,1],[-2,0,2],[-1,0,1]]
    k_y = [[-1,-2,-1],[0,0,0],[1,2,1]]
    image = np.pad(np.array(image), pad_width=1, mode='constant', constant_values=0).tolist()
    G_x = gx(k_x, image)
    G_y = gy(k_y, image)
    G = [[0]*len(G_x[0]) for _ in range(len(G_x))]
    for i in range(len(G)):
        for j in range(len(G[0])):
            G[i][j] = math.sqrt(G_x[i][j]**2 + G_y[i][j]**2)
    # G = [row[1:-1] for row in G[1:-1]]
    return G
    