def accuracyscore(a,b):
    n1=np.array(a)
    n2=np.array(b)
    ac=np.sum((n1==n2)/len(n1))
    return ac
import numpy as np
a=[[1],[2],[3]]
b=[[4],[2],[6]]
print(accuracyscore(a,b))