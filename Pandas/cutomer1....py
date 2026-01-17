import numpy as np
import pandas as pd
df=pd.read_csv("C:/Users/NRIPAN SABU/Downloads/customer1 (3).txt",sep=(','),header=None)
df.columns=['id','fname','lname','age','prof','location']
print(df.isna().sum())
df1=(df.fillna('india'))
print(df1)
print(df1.isna().sum())
df2=df1.iloc[:,1:]
print(df2) #==>1

df3=df1.loc[df1['age']>50].sort_values(by='age') [['fname','lname','age','prof']]
print(df3) #==>2

df4=df1.loc[df1['age']<30].sort_values(by='age') [['fname','lname','age','prof','location']]
print(df4)  #==>3

df5=df1.loc[(df1['age']>50)&(df1['location']=='india')].sort_values(by='age') [['fname','lname','age','prof','location']]
print(df5)    #==>4

df6=df1.sort_values(by='age',ascending=False) [['fname','lname','age','prof']].head(5)
print(df6)    #==>5

# df2=df1.sort_values(by='age') [['fname','lname','age','prof']].head(3)
# print(df2)    ==>6

# df2=df1.loc[df['location']=='india'] [['fname','lname','age','prof']]
# print(df2)    ==>7

# df2=df1.loc[(df['location']=='india')&(df['age']>50)]  [['fname','lname','age','prof']]
# print(df2)    ==>8

df7=df1.loc[df1['location']=='india'].sort_values(by='age',ascending=False).head(2)  [['fname','lname','age','prof']]
print(df7)      #==>9

# df2=df1.loc[df1['location']=='india'].sort_values(by='age').head(1)  [['fname','lname','age','prof']]
# print(df2)     ==>10
#
# df2=df1.loc[df1['prof']=='pilot'].sort_values(by='age',ascending=False).head(1)  [['fname','lname','age']]
# print(df2)     ==>11

# df2=df1.loc[(df1['location']=='us')&(df1['age']>50)]  [['fname','lname','age']]
# print(df2)        ==>12
#
# df2=df1.loc[df1['location']=='uk'].sort_values(by='age').head(3)  [['fname','lname','age','prof']]
# print(df2)
#
# df3=df1.drop_duplicates()