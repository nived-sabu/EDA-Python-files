# filtering function==> loc

# SYNTAX :

# newdfname=oldddfname.loc[olddfname['colname']condition]
# df1=df.loc[df[age]>22]


import numpy as np
import pandas as pd
df=pd.read_csv("C:/Users/NRIPAN SABU/Downloads/sample4 (2).txt",sep=',',header=None)
df.columns=['id','fname','lname','age','phno','location']
# print(df)
# df1=df.loc[df['age']>22]
# print(df1)
df1=df.loc[df['age']==21] [['fname','lname','age','phno']]
# print(df1)

# df2=df.loc[df['age']==23] [['fname','lname','age']]
# print(df2)

df3=df.loc[df['location']=='Chennai'] [['fname','lname','age','phno','location']]
# print(df3)

df4=df.loc[(df['age']>23) & (df['location']=='Chennai')] [['fname','lname','age']]
print(df4)

