def MinMaxScaler(k):
  import numpy as np
  y=(k-min(k))/((max(k)-(min(k))))
  return y
import numpy as np
X=np.array([[1],[2],[3],[4],[5]])
print(MinMaxScaler(X))