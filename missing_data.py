##### 1.find the missing data
import numpy as np
import pandas as pd

#### isna(), fillna(),dropna()

data={
    "A":[1,2,np.nan,4,5],
    "B":[1,2,3,4,5],
    "C":[1,2,3,np.nan,np.nan],
    "D":[1,np.nan,np.nan,np.nan,5],
}
df = pd.DataFrame(data)
print(df)

print(df.isna().sum())  #### it check any null value is row
print(df.isna().any()) #### it check any null value is any colum

#### 2.remove the missing data
print(df.dropna())
print(df.dropna(thresh=3)) ### thresh : it means at least 3 non null value into each row if it not it remove row 


#### 3. filling the missing data   
print(df.fillna(0))  ### it alwas fill colum wise

###  filling the missing data to diffrent num in each coolumn
values={"A":100,"B":200,"C":300,"D":400}
print(df.fillna(value=values))

print(df.fillna(df.mean()))