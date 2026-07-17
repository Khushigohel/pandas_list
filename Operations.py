import numpy as np 
import pandas as pd 

####### DataFrames Basic Operations

df1 = pd.DataFrame({
    'A': [1, 2, 3, 4, 5],
    'B': [10, 20, 30, 40, 50],
    'C': [100, 200, 300, 400, 500]
})
print(df1)

### shape
print(df1.shape)
print(df1.columns)
print(df1.info)
print(df1.describe())
print(df1['A'] + 10) ### broadcating


######### Dataframe applying function
def squre(x):
    return x * x

print(df1['B'].apply(squre))
df1['B'] = df1['B'].apply(squre)
print(df1)

#### creae new column
df1['D'] = df1['B'].apply(squre)
print(df1)