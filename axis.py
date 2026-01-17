import numpy as np
c=np.array([[1,2,3,4,5],[2,3,4,5,6],[3,4,5,6,7],[4,5,6,7,8],[5,6,7,8,9]])
d=np.sum(c,axis=0)
print(d)
d=np.sum(c,axis=1)
print(d)
# AXIS = 0 MEANS COLUMN
# AND AXIS = 1 MEANS IT REPERESENTS ROW
