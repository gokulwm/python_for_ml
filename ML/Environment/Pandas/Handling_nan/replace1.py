import pandas as pd
import numpy as np

df = pd.read_csv("D:/python_pgm/Python_for_ML/notes/UNZIP_FOR_NOTEBOOKS_FINAL/03-Pandas/movie_scores.csv")
print(df.head())
print()

print(df.fillna("Hi"))
print()

print(df.fillna(df.mean()))
print()

#by col
print(df["sex"].fillna(value="email"))

#by row
print(df.iloc[2].fillna("Best"))