import pandas as pd
import numpy as np

dt = pd.read_csv("D:/python_pgm/Python_for_ML/notes/UNZIP_FOR_NOTEBOOKS_FINAL/03-Pandas/tips.csv")
print(dt)
print()

#Accessing single col
print(dt["Payer Name"], type(dt["Payer Name"]))
print()

#Accessing multiple cols
print(dt[["total_bill", "Payer Name"]], type(dt[["total_bill", "Payer Name"]]))
print()

#Creating new col / Updating col
dt["tip_percent"] = np.round((dt["tip"] / dt["total_bill"])* 100, 2);
print(dt)
print()

#Deleting a col
print(dt.drop("tip_percent", axis=1))  #not inplace by default