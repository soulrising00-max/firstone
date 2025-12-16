from preprocessing.metric import MinMaxScaler
import numpy as np
X=np.array([[1],[2],[3],[4],[5]])
print(MinMaxScaler(X))

from preprocessing.std import StandardScaler
print(StandardScaler(X))

from metrics.meansquareerror import meansqerror
a = [[1, 2, 3], [4, 5, 6]]
b = [[1, 2, 3], [4, 0, 6]]
print(meansqerror(a, b))

from metrics.meanabsoluteerror import maberror
print(maberror(a, b))

from metrics.meanabsolutepercentageerror import meanabpererror
print(meanabpererror([1, 2, 3], [1, 2, 2]))