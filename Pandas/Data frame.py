import numpy as np
import pandas as pd

lst=[[101,'nived','s',22,'bigdata',10000],
     [102,'george','pz',22,'data science',1000],
     [103,'alosh','r',21,'MERN',1000]]
df=pd.DataFrame(lst)
df.columns=['id','fname','lname','age','prof','salary']
print(df)
