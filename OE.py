import numpy as np
import pandas as pd

mycsv = pd.read_csv("test1.csv")

df = pd.DataFrame(mycsv)

s = (df.dtypes == 'object')
object_cols = list(s[s].index)

df_copy = df.copy()

print("Categorical variables:")
print(object_cols)

for i,e in enumerate(object_cols):
    unique_values = df_copy[object_cols[i]].dropna().unique()

    sorted_values = np.sort(unique_values)

    for i,obj in enumerate(object_cols):
        j = 0
        while(j<df.shape[0]):
            i=0
            for i,val in enumerate(sorted_values):
                if(mycsv[obj][j] == sorted_values[i]):
                    df_copy.loc[j,obj] = i
            j+=1

print(df_copy)



