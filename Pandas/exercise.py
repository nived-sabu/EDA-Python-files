import numpy as np
import pandas as pd
df=pd.read_csv("C:/Users/NRIPAN SABU/Downloads/Expanded_Employee_Details_SQL_Task.xlsx - Sheet1.csv")
print(df.columns)
print(df)
print(df.shape)
df1=df.Department
print(df1)
df2=df.loc[df['Status']=='Active']
print(df2)
df3=df.loc[(df['Status']=='On Leave')|(df['Status']=='Inactive')]
print(df3)
