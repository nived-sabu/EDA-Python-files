import numpy as np
import pandas as pd
df=pd.read_csv("C:/Users/NRIPAN SABU/Downloads/heart.csv",sep=(','))
# 1.
print(df)

# 2.
df1=df.groupby('target') ['target'].count()
print(df1)

# 3
df2=df.loc[df['age']>75].groupby('target') ['target'].count()
print(df2)

# 4
df3=df.loc[df['age']<45].groupby('target') ['target'].count()
print(df3)

# 5
df4=df.sort_values(by='age',ascending=False).head(3)
print(df4)

# 6
a=df.iloc[:,:-1]
b=df.iloc[:,-1]
# 7
print(df.isna().sum())

# 8
x=df['trestbps'].mean()
df['trestbps'].fillna(x,inplace=True)
print(x)
print(df.isna().sum())
y=df['restecg'].mean()
df['restecg'].fillna(y,inplace=True)
print(df.isna().sum())
z=df['thalach'].mean()
df['thalach'].fillna(z,inplace=True)
print(df.isna().sum())
u=df['ca'].mean()
df['ca'].fillna(u,inplace=True)
print(df.isna().sum())
v=df['thal'].mean()
df['thal'].fillna(v,inplace=True)
print(df.isna().sum())
df.to_csv("C:/Users/NRIPAN SABU/Downloads/clean_heart2.csv",index=False)

