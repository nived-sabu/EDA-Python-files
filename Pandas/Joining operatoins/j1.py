#        JOINING OPERATIONS

# 1.Inner joining

# 2. left outer joining

#3. right outer joining

#4.full outer joining

import numpy as np
import pandas as pd
dict={'id':[1,2,3],'fname':['abc','defg','hijk'],'lname':['a','b','c'],'age':[12,13,12]}
dict2={'prof':['bigdata','python','mern'],'id':[2,3,4],'salary':[2000,3000,2500],'locaton':['ekm','ktm','tsr']}
df=pd.DataFrame(dict)
df1=pd.DataFrame(dict2)

print(df)
print('*'*100)
print(df1)

# syntax==>

# newdfname=pd.merge(firstdfname,seconddfname,on='common field',how='joining type')

# 1. Inner joining : it prints all the matching rows from both dataframe
print('*'*100)
df2=pd.merge(df,df1,on='id',how='inner')
print(df2)
print('*'*100)


# 2. Left outer joining : it prints all the rows from the first dataframe and only the matching ones from the second dataframe.
#                             unmatching values of second dataframe will be considered as missing values(NaN).

df3=pd.merge(df,df1,on='id',how='left')
print(df3)
print('*'*100)


# 3. Right outer joining : it prints all the rows from the second dataframe and only the matching ones from the first dataframe.
# #                             unmatching values of second dataframe will be considered as missing values(NaN).

df4=pd.merge(df,df1,on='id',how='right')
print(df4)
print('*'*100)


# 4. Full outer joining :

df5=pd.merge(df,df1,on='id',how='outer')
print(df5)