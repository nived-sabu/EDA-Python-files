# inorder for sorting we use sort value function

# function==>

# sort_value

# syntax ==>

# newdfname=olddfname.sort_values(by='column')

df1=df.sort_values(by='age')
# print(df1)

# inorder to sort in descending order use ==>

df2=df.sort_values(by='age',ascending=False)
print(df2)