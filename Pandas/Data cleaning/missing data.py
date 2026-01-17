import numpy as np
import pandas as pd
df=pd.read_csv("C:/Users/NRIPAN SABU/Downloads/missing_data.csv",sep=(','))
print(df.isna().sum())#used to check the missing values
# fillna() ==> used to fill overall with a data

# df.fillna(300,inplace=True)
# print(df.isna().sum())
# print(df)

# filling a specific column

# df['Calories'].fillna(300,inplace=True)
# print(df.isna().sum())
# print(df)

# df['Date'].fillna("'2020/12/31'",inplace=True)
# print(df.isna().sum())
print(df)
# print(df.isna().sum())
# print('*'*100)

# mean ==> only does when the whole column data is integer and float

# x=df['Calories'].mean()
# df['Calories'].fillna(x,inplace=True)
# print(df)
# print(df.isna().sum())

# median ==> only does when the whole column data is only integer(middle number)

# x=df['Calories'].median()
# df['Calories'].fillna(x,inplace=True)
# print(df)
# print(df.isna().sum())
# print(x)

# mode ==> most repeated value

# x=df['Date'].mode()[0]
#
# df['Date'].fillna(x,inplace=True)
# print(df)
# print(x)


# Dropna()  ==> used for droppping an entire row

# 1.droping rows of all the missing values
# df.dropna(inplace=True,ignore_index=True)
# print(df)
# print(df.isna().sum())

#1. inorder to remove rows of specific columns

# df.dropna(subset='Date',inplace=True,ignore_index=True)
# print(df)
# print(df.isna().sum())
#
# df.dropna(subset='Calories',inplace=True,ignore_index=True)
# print(df)
# print(df.isna().sum())


# how to handle wrong data

# height        weight
# 160           60
# 150           50
# 180           80
# 400           500  ==> now this is a wrong data
#
df.loc[7,'Duration']=45
print(df)
x=df['Calories'].mean()
for i in df.index:
    if df.loc[i,'Calories']>400:
            df.loc[i,'Calories']=x
print(df)