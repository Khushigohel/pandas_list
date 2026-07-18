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
df['episode_count'].astype(int)

print(df)
            
        

#make a new column for time stamp
print(df.loc[1]['Title'])
        
def extraction_time(txt):
    check = False
    data = ""
    for i in range(len(txt)):
        if txt[i] == ')':
            for j in range(i+1,i+20):
                data += txt[j]

            return data
df['Extract_Time'] = df['Title'].apply(extraction_time)
print(df)
            


#which anime has the highest score
print(df[df['Score'] == df['Score'].max()]['Title'])


#give me top 5 highest scoring anime
print(df['Title'].head())


#which anime has the highest episode count
print(df[df['episode_count'] == df['episode_count'].max()])


#animes with top 5 episode count
print(df.sort_values(by='episode_count', ascending=False).head())


#which is the longest running anime
print(df[df['Extract_Time'] == df['Extract_Time'].max()])
print(df.loc[df['Extract_Time'].idxmax()])