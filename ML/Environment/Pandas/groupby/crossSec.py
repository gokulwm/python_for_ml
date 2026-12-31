import numpy as np
import pandas as pd

dt = pd.read_csv("D:/python_pgm/Python_for_ML/notes/UNZIP_FOR_NOTEBOOKS_FINAL/03-Pandas/mpg.csv")
print(dt)
print()

group = dt.groupby(["model_year", "cylinders"])
dtgroup = group.mean()
print(group)
print()
#Note : using xs only one key can be retrived

#Taking the outer level using xs
print(dtgroup.xs(key=80, level="model_year"))
print()
print(dtgroup.loc[[80, 70]])
print()

#Taking single value
print(dtgroup.xs((70, 4)))
print()


#Taking inner level
print(dtgroup.xs(key=4, level="cylinders"))
print()

#For multiple inner level catching as outer level
groupedInner = dt[dt["cylinders"].isin([4, 8])].groupby(["model_year", "cylinders"]).mean()
print(groupedInner)
print()

print(groupedInner.xs(key=78, level="model_year"))
print()

#Sort ans swap level

print(groupedInner.sort_index(level="model_year", ascending=False))
print()

print(groupedInner.swaplevel())
print()
print(groupedInner.swaplevel().sort_index(level="cylinders"))
print()