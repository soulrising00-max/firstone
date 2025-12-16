def maberror(a, b):
    import numpy as np
    a1 = np.asarray(a)
    b2 = np.asarray(b)
    k = np.abs(b2 - a1)
    return float(np.mean(k))
import numpy as np
a = [[1, 2, 3], [4, 5, 6]]
b = [[1, 2, 3], [4, 0, 6]]
print(maberror(a, b))
