import pandas as pd
import numpy as np

df = pd.read_csv("D:/python_pgm/Python_for_ML/notes/UNZIP_FOR_NOTEBOOKS_FINAL/03-Pandas/tips.csv")
print(df.head())
print()

print(df.describe())
print()

#Sorting, a list of col is sent so that if the first col has same value then the second col comparison is done

print(df.sort_values("tip", axis = 0, ascending=False))
print()
print(df.sort_values(["total_bill", "tip"]))
print()

#Max and min of cols

print(df["tip"].max())
print(df.iloc[df["tip"].idxmax()])

#Correlation coeff between numeric cols

print()
print(df.corr())
print()

#Value count to display the unique value in a col and its count

print(df["sex"].value_counts())
print()

print(df["Payer Name"].unique())
print(df["Payer Name"].nunique())
print()

#Replacing value in col to other

df["sex"] =df["sex"].replace(["Male", "Female"], ["F", "M"])
print(df.head())
print()

#Map is used to large no of unique value

mapp = {"M": "F", "F": "M"}
df["sex"] = df["sex"].map(mapp)
print(df.head())
print()

#nlargest and nsmallest based on a col

print(df.nlargest(2, "tip"))
print(df.nsmallest(2, "tip"))

#Duplicates - to find which are duplicates and which are not

df2 = pd.DataFrame({"A" : [1, 2, 2], "B":[4, 5, 6]})
print(df2)
print()

dupli = df2["A"].duplicated()  #True means the element is duplicated
print(df2[dupli])  #Gives the values that are dunplicated
print()

#Delete duplicates

df2["A"] = df2["A"].drop_duplicates()
print(df2)

#sampling

print(df.sample(23))
print()

#between

print(df[df["tip"].between(3, 5, inclusive="both")])
print()