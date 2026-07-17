###### GroupBy
import pandas as pd
import numpy as np

data = {
    'Category': ['A', 'B', 'A', 'B', 'A', 'B', 'A', 'B'],
    'Store': ['S1', 'S1', 'S2', 'S2', 'S1', 'S2', 'S2', 'S1'],
    'Sales': [100, 200, 150, 250, 120, 180, 200, 300],
    'Quantity': [10, 15, 12, 18, 8, 20, 15, 25],
    'Date': pd.date_range('2023-01-01', periods=8)
}
df = pd.DataFrame(data)
print(df)

#### group # Group by Category and calculate the sum of Sales
cat = df.groupby('Category')['Sales'].sum()
print(cat)

#### # Group by Store and calculate the sum of Sales
store=df.groupby('Store')['Sales'].sum()
print(store)

#### # Group by multiple columns
# Group by Category and Store
cat=df.groupby(['Category','Store'])['Sales'].sum()
print(cat)


######## Aggregation
print(df['Sales'].mean())

print(df['Sales'].agg(['mean','sum','min','max','count','std','median']))
