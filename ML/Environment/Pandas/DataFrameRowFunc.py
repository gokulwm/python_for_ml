import pandas as pd
import numpy as np

dt = pd.read_csv("D:/python_pgm/Python_for_ML/notes/UNZIP_FOR_NOTEBOOKS_FINAL/03-Pandas/tips.csv")
print(dt)
print()

#Setting a unique col as rowindex
dt2 = dt.set_index("Payer Name")
print(dt2, "\n", dt2.index, len(dt2.index))
print()

#Accessing by numeric index
print(dt2.iloc[0:4], type(dt2.iloc[0]))
print()

#Accessing by labled index
print(dt2.loc["Michelle Hardin"])
print()
print(dt2.loc[["Michelle Hardin", "Christy Cunningham"]])
print()

#Resetting the col taken to label row
dt2 = dt2.reset_index()
print(dt2)
print()

dt2 = dt2.set_index("Payment ID")
print(dt2)
print()

#Removing a row from dataframe based on label index
dt2 = dt2.drop("Sun5260", axis=0)
print(dt2)
print()

#Appending new row
new_row = pd.Series(["Gokul", 16.99, 1.01, "Male", "No", "Wed", "Lunch", 2, 10, 343124324], ["Payer Name","total_bill","tip","sex","smoker", "day","time","size","price_per_person","CC Number"], name="Wed243")
print(new_row)
dt2 = dt2.append(new_row)
print(dt2)