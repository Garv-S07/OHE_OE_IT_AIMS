import pandas as pd
import numpy as np

mycsv = pd.read_csv("test1.csv")

df = pd.DataFrame(mycsv)

df_copy = df.copy()

s = (df.dtypes == 'float64')
object_cols = list(s[s].index)

print("Categorical variables:")
print(object_cols)

size = df.shape[0]
sum = 0 
mean = 0

for i,cols in enumerate(object_cols):
    clean_value = df_copy[object_cols].dropna()
    length = clean_value.shape[0]
    j = 0
    while(j<length):
        sum+=clean_value.iloc[j]
        j+=1

    mean = sum/length

df_copy.fillna(mean, inplace=True)

print(df_copy)