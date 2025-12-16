import numpy as np
def meansqerror(a, b):
    import numpy as np
    yt = np.array(a, dtype=float)
    yp = np.array(b, dtype=float)
    if yt.shape != yp.shape:
        raise ValueError("a and b must have the same shape")
    diff = yt - yp
    return float(np.mean(np.square(diff)))
a = [[1, 2, 3], [4, 5, 6]]
b = [[1, 2, 3], [4, 0, 6]]
print(meansqerror(a, b))