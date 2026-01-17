import numpy as np
import pandas as pd
df=pd.read_csv("C:/Users/NRIPAN SABU/Downloads/customer1 (3).txt",sep=(','),header=None)
df.columns=['id','fname','lname','age','prof','location']
print(df)
# mean()

# syntax==>

# olddfname=newdfname.groupby('colname') ['colname'].mean()


df1=df.groupby('prof') ['age'].mean()
print(df1)
