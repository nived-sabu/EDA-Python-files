import numpy as np
import pandas as pd
df1=pd.read_csv("C:/Users/NRIPAN SABU/Downloads/student.csv")
df2=pd.read_csv("C:/Users/NRIPAN SABU/Downloads/result.csv")
df=pd.merge(df1,df2,on='roll',how='inner').loc[df2['res']=='pass'] [['name','roll','res']]
print(df)
print(df.index)
print(len(df.index)) #1
print(df.shape[0])   #2

# both 1 and 2 can be used to find the count
