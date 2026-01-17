# name,age,salary,dat,amount
# Age above 26 name,age,salary,dat
# age minimum 1 emp  name,age,location,dat,amount
# Latest date,name,age,salary,dat,amount
import numpy as np
import pandas as pd
df1=pd.read_csv("C:/Users/NRIPAN SABU/Downloads/custom_windows.csv",sep=(','))
df2=pd.read_csv("C:/Users/NRIPAN SABU/Downloads/order_windows.csv",sep=(','))
# 1.
df=pd.merge(df1,df2,on='id',how='inner') #
print(df)
df6=df[['name','age','salary','dat','amount']]
print(df6)
# 2.
df3=df.loc[df['age']>26] [['name','age','salary','dat']]
print(df3)

# 3.
df4=df.sort_values(by='age') [['name','age','location','dat','amount']].head(1)
print(df4)

# 4.
df5=df.sort_values(by='dat',ascending=False) [['name','age','salary','dat','amount']].head(1)
print(df5)
