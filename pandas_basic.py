'''
pandas is library to data analsis,data cleaning,data manipulation
'''

##### pandas series
### it is 1d array it holding multiple data. series can be display vertical. here labels is called index

import numpy as np
import pandas as pd

lst=[10,20,30]
labels=['A','B','C']
d={1:10,2:20,3:30}
arr=np.array([1,2,3,4])

data = pd.Series(lst)  ### vertical store data 
print(data)
print(pd.Series(lst,index=labels))
print(pd.Series(arr))
print(pd.Series(d))


############################ data frame ###################
#### create data frame

##### 1. create data frame using dictonary
data={
    'Name':["java","python","numpy"],
    "Age":[23,22,21],
    "city":["Umreth","Surat","Jaipur"],
    "Salary":[20000,30000,40000]
}
print(pd.DataFrame(data))


#### create dataframe using list
data_list=[
    ["java","python","numpy"],
    [23,22,21],
    ["Umreth","Surat","Jaipur"]
]
df = pd.DataFrame(data_list)
print(df)

colum=["Name","Age","City"]
print(pd.DataFrame(data_list,columns=colum))


####### 2. selection and indexing column

data={
    'Name':["java","python","numpy"],
    "Age":[23,22,21],
    "city":["Umreth","Surat","Jaipur"],
    "Salary":[20000,30000,40000]
}
df=pd.DataFrame(data)
print(df['city'])
print(df[['Name','city']])


###### create new column
df['designation']=["doctor","developer","manager"]
print(df)

#### remove column
print(df.drop('designation',axis=1,inplace=True))   #### 0,1 here 0 mean index 0,1,2 etc(left to right) and column is it top to bottem 

#### here inplace can delete the column inside to memory and drop can only copy to delete not inside memory
#### multiple delete
print(df.drop(["Name","Age"],axis=1))

print(df.drop(0,axis=0))  #### to drop row 


######## selecting rows use loc
print(df)
print(df.loc[0])    
print(df.loc[[0,1]])


##### selecting subsets of rows and column
data={
    'Name':["java","python","numpy"],
    "Age":[23,22,21],
    "city":["Umreth","Surat","Jaipur"],
    "Salary":[20000,30000,40000]
}
df=pd.DataFrame(data)
print(df)

print(df.loc[[0,1]][["city","Salary"]])
print(df.loc[[1,2]][["Name","Age"]])


###### condition selection
### 1 con :  i only want see those people whose  age above 22
print(df[df['Age'] > 22])

### 2 con : i only want see those people whose  age above 22 and their city must be umrejt
print(df[(df["Age"] > 22) & (df["city"] == "Umreth")])
