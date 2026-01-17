                # FLATTEN
# ..........................................
#flatten()==> this function is used to convert any matrix into one diamensional matrix

import numpy as np
a=np.array([[3,4,5,1],[4,5,6,2],[5,6,7,3]])
print(a)
print(a.ndim)
b=a.flatten()
print(b)
print(b.ndim)