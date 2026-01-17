import numpy as np
a=np.array([5,6,3,4,2,1,0,4,5])
print(a)
b=np.max(a)
print(b)
a=np.array([[1,2,3,4,5],[2,3,4,5,6],[3,4,5,6,7],[4,5,6,7,8],[5,6,7,8,9]])
print(a)
b=np.max(a)
print(b)
# inorder to find column wise or row wise max use axis
b=np.max(a,axis=1)
print(b)

