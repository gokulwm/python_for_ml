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

"""Here we dont use and or because it just looks on the value, it cant broadcast, so we use & | in pandas"""

print(dt[(dt["sex"] == 'm') | (dt["post_movie_score"] >= 9)])  #ssyntax - (bool_arr) this has to followed in multiple conditon
print()

#Condition based on presence

"""using isin(iterable) method of the df"""

print(dt[dt["sex"].isin(["m", "f"])])

#Combination

print(dt[(dt["sex"].isin(["m", "f"])) & (dt["pre_movie_score"].notna())])