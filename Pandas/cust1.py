import numpy as np
import pandas as pd
df=pd.read_csv("C:/Users/NRIPAN SABU/Downloads/customer1 (3).txt",sep=(','),header=None)
df.columns=['id','fname','lname','age','phno','location']
print(df.columns)

# total number of missing value
# isna()
# .........................................

print(df.isna().sum())


# how to fill a missing value

# fnction==> fillna()
# ....................................................
# this function fill all the missing values with the values we provide in a common way
#
# df1=(df.fillna('india'))
# print(df1.isna().sum())
# print(df1)

# To get  values from inbetween we can use iloc function

# iloc()
# .............................................

# df1=df.iloc[15:21]#(1 diamensional slicing)
# print(df1)

# df1=df.iloc[2:30,1:4]#first one is for rows and the second one is for columns(2 diamensional slicing)
# print(df1)

# x=df.iloc[:,0:4]
# print(x)
#
# y=df.iloc[:,5:6]
# print(y)

df1=df.sort_values(by='age')
print(df1)
#
# # inorder to sort in descending order use ==>
#
df2=df.sort_values(by='age',ascending=False)
print(df2)
#
# #                Hierarchy order
# # loc >> sort >> column >> row