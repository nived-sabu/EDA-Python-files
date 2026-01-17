import numpy as np
import pandas as pd
df=pd.read_csv("C:/Users/NRIPAN SABU/Downloads/customer1 (3).txt",sep=(','),header=None)
df.columns=['id','fname','lname','age','prof','location']
# df1=df.groupby('prof') ['prof'].count().sort_values(ascendi)
# print(df1)
# df1=df.loc[df['location']=='india'].groupby('prof') ['prof'].count().sort_values(ascending=False)
# print(df1)
df1=df.groupby('location') ['location'].count().sort_values(ascending=False)
print(df1)
df2=df.loc[df['location']=='india'].groupby('prof') ['prof'].count().sort_values(ascending=False)
print(df2)