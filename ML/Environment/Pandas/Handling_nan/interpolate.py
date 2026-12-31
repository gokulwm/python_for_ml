import pandas as pd
import numpy as np

df = pd.read_csv("D:/python_pgm/Python_for_ML/notes/UNZIP_FOR_NOTEBOOKS_FINAL/03-Pandas/movie_scores.csv")
print(df)
print()

print(df.interpolate())
print()
print(df.interpolate(method="linear", axis=0))
print()
print(df.interpolate(limit_area="outside"))
print()
print(df.interpolate(limit=1))
print()
print(df.interpolate(limit=1, limit_direction="backward"))
print()
#print(df.interpolate(axis=1, limit=1)) # Not possible since col is not numeric
print()

df = df.set_index("first_name")
print(df)
print()
#print(df.interpolate(method="index"))  # here as we gave index as method, camputation will be done based on spacing between index, for that index has to numeric which is not in this case, so we get error
df2 = pd.DataFrame(np.array([1, np.nan, 9, 16]))
print(df2)
print()
df2[1] = np.array([1, np.nan, 27, 64])
print(df2)
print(df2.reset_index(drop=False))
print()
print()
print(df2.index, df2.columns)
print(df2.interpolate())
print()

#Splice is used to fill value as per the order of number give as argument

print(df2.interpolate(method="spline", order=2))  #order+1 represents the minimum known value to be in each col