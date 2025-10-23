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

    for title in sorted_values:

        title_name = f"{title}"

        df_copy[title_name] = (df_copy[e] == title).astype(int)

print(df_copy)