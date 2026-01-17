 # count

 # syntax==>

 # new dfname=olddfname.groupby('colname') ['colname'].count()

import numpy as np
import pandas as pd
df=pd.read_csv("C:/Users/NRIPAN SABU/Downloads/sample4 (2).txt",sep=(','),header=None)
df.columns=['id','fname','lname','age','phno','location']
df1=df.groupby('location') ['location'].count() \
      .sort_values(ascending=False)
print(df1)

# hierarchy order

# loc  count sort colname head/tail


import numpy as np
import pandas as pd
df=pd.read_csv("C:/Users/NRIPAN SABU/Downloads/sample4.txt",sep=(','),header=None)
df.columns=['id','fname','lname','age','phno','location']
df1=df.groupby('location') ['location'].count() \
      .sort_values(ascending=False)
print(df1)