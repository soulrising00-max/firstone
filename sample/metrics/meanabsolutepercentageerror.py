def meanabpererror(a, b, *, axis=None, epsilon=1e-8):
    import numpy as np
    a1 = np.asarray(a, dtype=float)
    b2 = np.asarray(b, dtype=float)
    denominator = np.where(a1 != 0, a1, epsilon)
    k = np.mean(np.abs((a1 - b2) / denominator), axis=axis) * 100.0
    return k
a=[1, 2, 3]
b=[1, 2, 2]
import numpy as np
print(meanabpererror(a, b))