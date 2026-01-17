import numpy as np
import pandas as pd
a=pd.Series([1,2,3,4])
b=pd.Series([5,6,7,8])
c=a.add(b)
print(c)

a=pd.Series([1,2,3,4])
b=pd.Series([1,2,3,4])
c=a.add(b)
print(c)