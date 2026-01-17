import numpy as np
import pandas as pd
df=pd.read_csv("C:/Users/NRIPAN SABU/Downloads/customer1 (3).txt",sep=(','),header=None)
df.columns=['id','fname','lname','age','prof','location']
print(df.isna().sum())
df1=df.fillna('india')
print(df1.isna().sum())

# 1

# df2=df1.shape[0]
# print(df2)

# 2

row_count=df1.drop_duplicates().shape[0]
print(row_count)

# 3

df2=df1.sort_values(by='age',ascending=False) [['fname','lname','age','prof','location']].head(10)
print(df2)

# 4
#
df3=df1.sort_values(by='age') [['fname','lname','age','prof','location']].head(5)
print(df3)

# 5

df4=df1.groupby('location') ['location'].count().sort_values(ascending=False)
print(df4)

# 6

# print(df1)
#
# 7

# df5=df1.groupby('age') ['age'].count().sort_values(ascending=False)
# print(df5)
#
# 8
#
# df6=df1.groupby('prof') ['prof'].count().sort_values(ascending=False)
# print(df6)
#
# 9==>a)

# df7=df1.loc[df1['location']=='india'].shape[0]
# print(df7)

# b)
#
df8=df1.loc[df1['location']=='india'].groupby('prof') ['prof'].count().sort_values(ascending=False)
print(df8)

# c)

df9=df1.loc[df1['location']=='india'].sort_values(by='age',ascending=False) [['fname','lname','age','prof','location']].head(3)
print(df9)
#
#
# # d)
#
# df10=df1.loc[df1['location']=='india'].sort_values(by='age') [['fname','lname','age','prof','location']].head(3)
# print(df10)
#
#
# # e)
#
# df11=df1.loc[(df1['location']=='india')&(df1['age']>40)] [['fname','lname','age','prof','location']]
# print(df11)
#
#
# # f)
#
# df12=df1.loc[(df1['location']=='india')&(df1['age']>30)&(df1['age'])<40].groupby('prof') ['prof'].count()
# print(df12)
#
#
# # 10
#
# # a)
#
# df13=df1.loc[df1['location']=='us'].shape[0]
# print(df13)
#
# # b)
#
# df14=df1.loc[df1['location']=='us'].groupby('age') ['age'].count()
# print(df14)
#
# # c)
#
# df15=df1.loc[df1['location']=='us'].groupby('prof') ['prof'].count().sort_values(ascending=False)
# print(df15)
#
# d)
#
# df16=df1.loc[(df1['location']=='us')&(df['prof']=='Civil engineer')&(df1['age']>30)] [['fname','lname','age','prof','location']]
# print(df16)
