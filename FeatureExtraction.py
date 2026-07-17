import pandas as pd
import numpy as np

df= pd.read_csv(r'anime.csv')
print(df)
print(df.head())
print()

#make a new column for episode count
print(df.loc[1]['Title'])

def extract_episodes(txt):
    check = False
    data = ""
    for i in txt:
        if i == ")":
            check = False
            return data
        if check == True: 
            data = data + i 
        if i == '(':
            check = True 

      
df['episode_count']=df['Title'].apply(extract_episodes)
df['episode_count']= df['episode_count'].str.replace(" eps","")

print(df)
            
        

#make a new column for time stamp
#which anime has the highest score
#give me top 5 highest scoring anime
#which anime has the highest episode count
#animes with top 5 episode count
#which is the longest running anime