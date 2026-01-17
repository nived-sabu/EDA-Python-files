import numpy as np
import pandas as pd
df=pd.read_csv("C:/Users/NRIPAN SABU/Downloads/customer1 (3).txt",sep=(','),header=None)
df.columns=['id','fname','lname','age','prof','location']
print(df)
# sum()

# syntax==>

# newdfname=olddfname.groupby('colname') ['colname'].sum()
df1=df.groupby('prof') ['age'].sum()
print(df1)