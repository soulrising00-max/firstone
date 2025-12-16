def StandardScaler(l):
    import numpy as np
    return (l - np.mean(l)) / np.std(l)
import numpy as np
X=np.array([[1],[2],[3],[4],[5]])
print(StandardScaler(X))