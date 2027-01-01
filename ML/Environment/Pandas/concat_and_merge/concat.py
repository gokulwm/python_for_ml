import numpy as np
import pandas as pd


#The below type of concatination is possible if two forms of dt are inherently present in same format of file
dt = pd.DataFrame({"A":["A0", "A1", "A2"], "B":["B0", "B1", "B2"]})
print(dt)
print()

dt2 = pd.DataFrame({"C":["C0", "C1", "C2"], "D":["D0", "D1", "D2"]})
print(dt2)
print()

#Concat aomg columns

print(pd.concat([dt, dt2], axis=1))
print()

#Concat along rows  -  always duplicates index

print(pd.concat([dt, dt2], axis=0))
"""As the colums are differn, new C and D cols will be created and assigned by duplicating index value"""
print()

#so inorder to concat bby rows the cols should overlap and the index range should be manually changed

dt2.columns = dt.columns
rowCon = pd.concat([dt, dt2])
print(rowCon)
print()
rowCon.index = range(rowCon.__len__())
print(rowCon)
print()

dt2.columns = 'C', 'D'
print(pd.concat([dt, dt2], axis=0).fillna("Not Applicable"))
print()