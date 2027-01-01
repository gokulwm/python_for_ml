import numpy as np
import pandas as pd

dt1 = pd.DataFrame({"LogId": [101, 102, 103], "Name": ["Gokul", "Gopi", "Rahul"]})
dt2 = pd.DataFrame({"LogId": [101, 102, 103], "Name": ["Gokul", "Harish", "Gopi"]})
print(dt1)
print()
print(dt2)
print()

#Inner merging - taking common ones
print(pd.merge(dt1, dt2, on="Name", how="inner"))
print()

#Left Merging - taking the full left df and filling NaN for values not in the right df
print(pd.merge(dt1, dt2, how="left", on="Name")) #On is defaultly the first common col
print()

#right merging
print(pd.merge(dt1, dt2, how="left", on="Name"))
print()
print(pd.merge(dt2, dt1, how="right", on="Name"))
print()

#Outer merging
print(pd.merge(left=dt1, right=dt2, how="outer", on="Name"))
print()

#Fixing suffixes for similar col name present in both df
print(pd.merge(dt1, dt2, on="Name", how="inner", suffixes=("_df1", "_df2")))
print()

#Merging using a df's row index and another df's col name
dt1 = dt1.set_index("Name")
print(dt1)
print()

print(pd.merge(dt1, dt2, how="inner", left_index=True, right_on="Name"))
print()

#merging where the col name is dissimilar but contents are same
dt1 = dt1.reset_index()
print(dt1)
print()

dt1.columns = ("Reg_Name", "LogId")

print(pd.merge(dt1, dt2, left_on="Reg_Name", right_on="Name", how="inner"))
print()