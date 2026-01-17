import numpy as np
import pandas as pd
df=pd.read_csv("C:/Users/NRIPAN SABU/Downloads/customer1 (3).txt",sep=(','),header=None)
df.columns=['id','fname','lname','age','prof','location']
print(df)

# max()

# syntax==>

# newdfname=olddfname.groupby('colname') ['colname'].max()

# each profession max age
df1=df.groupby('prof') ['age'].max().sort_values()
print(df1)

# df2=df.groupby('')