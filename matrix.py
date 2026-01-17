# zero matrix

# every elements of the matrix acts as zero

# [0,0,0]
# [0,0,0]
# [0,0,0]
import numpy as np
a=np.zeros([1,3,4],dtype=int)
print(a)
print(a.ndim)

# full matrices

# filling all the elements with number we provide


# [6,6,6]
# [6,6,6]

a=np.full([3,4],6)#full==> full matrix
print(a)

# identity matrix

# all the diagonal elements are ones and all others are zero

# [1,0]
# [0,1]

# [1,0,0]
# [0,1,0]
# [0,0,1]

import numpy as np
a=np.eye(4,dtype=int)#eye==> identity
print(a)