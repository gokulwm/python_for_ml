import pandas as pd
import numpy as np

df = pd.read_csv("D:/python_pgm/Python_for_ML/notes/UNZIP_FOR_NOTEBOOKS_FINAL/03-Pandas/tips.csv")

#  data_column.apply(any function is used to apply a particular function for a particular column alone inorder to make any custom changes that are not present as inbuilt function in numpy)

print(df.head())
print()

#the requirement is to add a new col that shows the last four digit of the cc
print(df.info())  #  Before creating any custom function, check the data type of the col where the function is going to be applied
print()

df["last4"] = df["CC Number"].apply(lambda x : str(x)[-4:])
print(df.head())
print()

def Rating(rate):
    if rate < 10:
        return "Worst", 0
    elif 10 <= rate <= 20:
        return "Good", 0
    return "Best", 0

df["Rating"] = df["total_bill"].apply(Rating)
print(df)
print()

"""Limitations in apply():
        it cant be used to pass multiple col value and must have only single arg and cant return mutiple value as it is apllicable for only single value
        it is possible to return multiple value, but it has no logcal meaning"""