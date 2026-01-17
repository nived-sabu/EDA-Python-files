import numpy as np
a=np.array([[3,4,5,1],[4,5,6,2],[5,6,7,3]])
print(a)
print(a.ndim)

print("*"*100)

b=a.reshape([4,3])
print(b)

print("*"*100)

b=a.reshape([2,6])
print(b)