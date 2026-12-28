import pandas as pd

dt = pd.read_csv("D:/python_pgm/Python_for_ML/notes/UNZIP_FOR_NOTEBOOKS_FINAL/03-Pandas/movie_scores.csv")
print(dt)
print()

#Single condition

boolarr = dt["sex"] == 'm'
print(boolarr, type(boolarr))
print()
print(dt[boolarr]) #Broadcasting
print()

#Multiple condition
