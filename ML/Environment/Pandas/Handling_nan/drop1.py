import pandas as pd
import numpy as np

df = pd.read_csv("D:/python_pgm/Python_for_ML/notes/UNZIP_FOR_NOTEBOOKS_FINAL/03-Pandas/movie_scores.csv")
print(df.head())
print()


print(df.isnull())
print()
print(df[df["sex"].isnull()])
print()

print(df[df["sex"].notnull()])
print()

print(df[(df["sex"].notnull()) & (df["pre_movie_score"].notnull())])
print()

#print(df.iloc[(df["sex"].notnull()) & (df["pre_movie_score"].notnull())]) bad syntax

print(df[df.notnull()])
print()

#Broadcasting is one primitive method of dropping nan entries



#Dropping usinh dropna method

print(df.dropna())  # Drops the nan value in the entire df, defaultly it drops by axis = 0
print()
print(df.dropna(thresh=1)) # Threshold means it should contain atleast that much non null value
print()
print(df.dropna(subset=["first_name", "pre_movie_score"]))  #by passing the subsets argument, the na in those subset cols will only be considered for finding the na
print()

#Droppung by col

print(df.dropna(axis=1))  # As all cols contains atleast one nana, all cols are reduced
print()
print(df.dropna(axis=1, thresh=0))
print()
print(df.dropna(axis=1, subset=[0, 2], thresh=2))