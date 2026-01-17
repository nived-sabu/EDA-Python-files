import numpy as np
a=np.array([5,6,3,4,2,1,0,4,5])
b=np.sort(a)
print(b)
#  SORT FUNCTIONS SORTS THE MATRIX IN ASCENDING ORDER  AS DEFAULT
# for printing in descending order first sort it in ascending order then do slicing with step -1

b=np.sort(a)[::-1]
print(b)

#         2D SORT

import numpy as np
a=np.array([[1,2,3,4,5],[2,3,4,5,6],[3,4,5,6,7],[4,5,6,7,8],[5,6,7,8,9]])
print(a)
print(a.ndim)

b=np.sort(a)
print(a)
#  IN 2D SORTING THE SORT FUNCTION SORTS THE MATRIX BASED ON THE ROW and in ascending order AS DEFAULT
b=np.sort(a,axis=1)
print(b)