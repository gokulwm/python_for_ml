import numpy as np
import pandas as pd

dt = pd.read_csv("D:/python_pgm/Python_for_ML/notes/UNZIP_FOR_NOTEBOOKS_FINAL/03-Pandas/mpg.csv")
print(dt)
print()

group = dt.groupby(["model_year", "cylinders"])
dtgroup = group.mean()
print(dtgroup)
print()

#For whole data frame
print(dtgroup.agg(["mean", "sum", "max", "min"]), type(dtgroup.agg(["mean"])))
print()

#For a single col
print(dtgroup["weight"].agg(["mean", "std", "sem"]))
print()

#For a set of col

print(dtgroup.agg({"mpg":["max", "min"], "weight":["sum", "std"]}))  #Nan is filled for not available data
print()

print(dt.groupby("model_year").agg({"mpg":["max", "min"], "weight":["sum", "std"]}))
print()

print(dt.groupby(["model_year", "origin"]).agg({"mpg":["max", "min"], "weight":["sum", "std"]}))
print()