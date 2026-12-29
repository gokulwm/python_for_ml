import pandas as pd
import numpy as np

#Creation from np n-d array

np.random.seed(101)
myarr = np.random.randint(0, 101, (2, 4, 2)).reshape(4, 4)
print(myarr)
print()
myindex = ["ROW1", "ROW2", "ROW3", "ROW4"]
mycolums = ["COL1", "COL2", "COL3", "COL4"]
mydata = pd.DataFrame(myarr)
mydata.info()
print(mydata)
print()
mydata = pd.DataFrame(myarr, myindex)
mydata.info()
print(mydata)
print()
mydata = pd.DataFrame(myarr, myindex, mycolums)
mydata.info()
print(mydata)
print(mydata.columns)
print(mydata.index)
print()
print(mydata.transpose())
print()

#Creation from csv file

dt = pd.read_csv("D:/python_pgm/Python_for_ML/notes/UNZIP_FOR_NOTEBOOKS_FINAL/03-Pandas/tips.csv")
print(dt)
dt.info()
print(dt.columns)
print(dt.index)
print(dt.transpose())
print()
print(dt.head(), type(dt.head()))
print()
print(dt.tail(24))
print()
print(dt.describe())
print()

#Creation from dict

df = pd.DataFrame({"A":[10, 20, 30], "B":[40, 50, 60]})
print(df)