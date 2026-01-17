import numpy as  np
import pandas as pd
df=pd.read_csv("C:/Users/NRIPAN SABU/Downloads/movies_cleaned_pandas (1).csv")
df.columns=['id','name','year','rating','duration']
print(df)

print(df.isna().sum())

# 1.

df1=df.shape[0]
print(df1)

# 2.
df2 = df.drop_duplicates(subset=['name', 'year', 'rating', 'duration'])
df3=df2.shape[0]
print(df3)

# 3

df4=df2.sort_values(by='year',ascending=False)
pd.set_option('display.width', None)
print(df4)


# 4

df5=df2.sort_values(by='rating',ascending=False).head(5) [['name','year','rating']]
# print(df5)

# 5

df6=df2.sort_values(by='rating').head(3)
# print(df6)

# 6

df7=df2.groupby('year') ['year'].count().sort_values(ascending=False)
print(df7)

# 7.

df8=df2.groupby('rating') ['rating'].count() \
       .sort_values(ascending=False)
print(df8)
print('*'*100)

# 8

df9=df2.loc[(df2['year']==2008)&(df2['rating']>3)] [['name', 'year', 'rating', 'duration']]
# print(df9)

# a)
df10=df9.shape[0]
print(df10)

# 9

df11=df2.sort_values(by='duration',ascending=False).head(1) [['name', 'year', 'rating', 'duration']]
print(df11)


# 10.

df12=df2.sort_values(by='rating').head(1) [['name', 'year', 'rating', 'duration']]
# print(df12)

# 11

df13=df2.loc[(df2['rating']>4)&(df2['year']>2005)] [['name', 'year', 'rating', 'duration']]
# print(df13)

# a

df14=df13.sort_values(by='rating',ascending=False)
# print(df14)

# b

df15=df13.sort_values(by='rating')
# print(df15)

# 12
df16=df2.loc[df2['year']==2008].shape[0]
# print(df16)

# 13

df17=df2.loc[(df2['year']>1975)&(df2['year']<2000)].shape[0]
# print(df17)

# 14

df18=df2.loc[(df2['year']>1975)&(df2['year']<2000)&(df2['rating']>3.5)].shape[0]
# print(df18)
