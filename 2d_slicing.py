import numpy as np
a=np.array([[1,2,3,4,5],[2,3,4,5,6],[3,4,5,6,7],[4,5,6,7,8],[5,6,7,8,9]])
print(a)
print(a.ndim)


# SYNTAX FOR 2D SLICING
# print(a[rows,columns])

print(a[1:3,:3])#rows==>1,2  columns==>0,1,2
# output will be
# [2 3 4]
# [3 4 5]
print("*"*100)
print(a[:4,1:3])
# same like d slicing but do it on both rows and columns.
print(a[1:4:2,1::2])
print(a[0,:])
print(a[:,0])

