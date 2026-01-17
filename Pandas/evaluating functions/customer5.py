# customer5

import numpy as np
import pandas as pd
df=pd.read_csv("C:/Users/NRIPAN SABU/Downloads/customer5.txt",sep=(','),header=None)
df.columns=['id','fname','lname','age','prof','location','salary']
print(df)
# 1

df1=df.groupby('prof') ['prof'].count().sort_values(ascending=False)
print(df1)

# 2

df2=df.groupby('prof') ['salary'].max().sort_values(ascending=False)
print(df2)

#3

df3=df.groupby('location') ['salary'].min().sort_values()
print(df3)

# 4

df4=df.groupby('prof') ['salary'].sum()
print(df4)

# 5.

df5=df.groupby('location') ['age'].mean()
print(df5)

# 6

df6=df.groupby('prof') ['age'].max()
print(df6)
