import numpy as np
import pandas as pd
df=pd.read_csv("C:/Users/NRIPAN SABU/Downloads/sample4 (2).txt",sep=(','),header=None)
df.columns=['id','fname','lname','age','phno','location']
# print(df)
# df1=df.iloc[:,1:5]
# print(df1)
df1=df.sort_values(by='age',ascending=False) [['fname','lname','age','phno']].head(2)
print(df1)

df2=df.sort_values(by='age') [['fname','lname','age','phno']].head(2)
print(df2)

df3=df.loc[df['location']=='Chennai'].sort_values(by='age',ascending=False) [['fname','lname','age','phno']].head(1)
print(df3)