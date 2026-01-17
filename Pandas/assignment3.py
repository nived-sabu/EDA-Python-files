import numpy as np
import pandas as pd
df = pd.read_csv("C:\\Users\\NRIPAN SABU\\Downloads\\txn_windows.csv", sep=',', header=0)
df.columns=['oid','date','cuid','pay_amount','category','product','city','state','method']
# print(df)

# 1

# df1=df.shape[0]
# print(df1)

# 2

# df1=df.loc[(df['date']>'01-01-2011')&(df['date']<'01-30-2011')] [['oid','cuid','date','category','product','state']]
# print(df1)

    # a
# df1=df.loc[(df['date']>'01-01-2011')&(df['date']<'01-30-2011')].shape[0]
# print(df1)
# 3
# df1=df.loc[(df['date']>'07-01-2011')&(df['date']<'07-30-2011')] [['oid','cuid','date','category','product','state']]
# print(df1)

#     b.)
# df1=df.loc[(df['date']>'07-01-2011')&(df['date']<'07-30-2011')].shape[0]
# print(df1)

# 4
# df1=df.groupby('category') ['category'].count().sort_values(ascending=False)
# print(df1)

# 5
# df1=[df['category']]
# print(df1)

# 6

# df1=df.groupby('method') ['method'].count()
# print(df1)

# 7

# df1 = df.loc[(df['date'] > '01-01-2011')&(df['date']<'07-30-2011')].shape[0]
# print(df1)

# 8

# df1=df.groupby('category') ['pay_amount'].sum()
# print(df1)

# 9

# df1=df.groupby('category') ['pay_amount'].max()
# print(df1)

# 10

# df1=df.groupby('category') ['pay_amount'].mean()
# print(df1)

# 11

# df1=df.groupby('method') ['pay_amount'].sum()
# print(df1)

# 12

# df1=df.loc[df['category']=='Indoor Games'].groupby('category')['pay_amount'].sum()
# print(df1)

# 13

df1=df.groupby('state') ['state'].count()
print(df1)