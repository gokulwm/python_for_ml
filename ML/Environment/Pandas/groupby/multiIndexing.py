import numpy as np
import pandas as pd

dt = pd.read_csv("D:/python_pgm/Python_for_ML/notes/UNZIP_FOR_NOTEBOOKS_FINAL/03-Pandas/mpg.csv")
print(dt)
print()

print(dt["origin"].value_counts())
print()

group = dt.groupby(["model_year", "cylinders"])
print(group.sum())
print()
print(group.describe().transpose())

print(type(group))  #This is not normal data frame object it is data frame group by object

print(dt)
print(group.mean().index)
print(group.mean().index.levels)


#Single level retriving of data
dt2 = group.mean()
print()
print(dt2)
print()

#Retriving the whole set using outer index
print(dt2.loc[80])
print()

#Retriving a particual value from the index multiIndex
print(dt2.loc[(80, 4)])
print()