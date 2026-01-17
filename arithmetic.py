import numpy as np
a=np.array([[5,6,4],[3,4,5],[1,2,3]])
print(a)
b=np.array([[4,3,2],[6,4,3],[5,5,4]])
print(b)
print("*"*100)

#         ADDTION
c=np.add(a,b)
print(c)

# order of both the matrices should be the same

#          SUBTRACTION

d=np.subtract(a,b)
print(d)

         # MULTIPLICATION

e=np.multiply(a,b)
print(e)

         # DIVISION

f=np.divide(a,b)
print(f)

        #  SQUARE

g=np.square(a)
print(g)

        #  SQUAREROOT

h=np.sqrt(a)
print(h)

         # DOT PRODUCT
# dot product means multiplying the first row of the first matrix with the first column of second matrix similarly completing the matrix
i=np.dot(a,b)# the number of columns of first matrix should be equal to the number of rows of the second matrix
print(i)#num of columns of 1st matrix  ==  num of rows of 2nd matrix.

