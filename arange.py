# arange

# arange=array range

import numpy as np
a=np.arange(1,21)
print(a)
b=a.reshape([4,5])
print(b)
print(b.ndim)
print('*'*100)


# this can be done in an easy way

a=np.arange(1,21).reshape([4,5])
print(a)
print('*'*100)

a=np.arange(1,21,2) #here the third value is read as incrementing step
print(a)
print('*'*100)
x=np.arange(5,51,5).reshape([1,2,5])
print(x)
print(x.ndim)