#Applying multiple col for complex function

import numpy as np
import pandas as pd

def quality(total_bill, tip):
    if tip/total_bill > 0.25:
        return "Generous"
    return "Selfish"

df = pd.read_csv("D:/python_pgm/Python_for_ML/notes/UNZIP_FOR_NOTEBOOKS_FINAL/03-Pandas/tips.csv")
print(df.head())
print()


#Using lambda expression

print(df[["total_bill", "tip"]], type(df[["total_bill", "tip"]]))
print()
df["Quality"] = df[["total_bill", "tip"]].apply(lambda df : quality(df[0], df[1]), axis = 1)  #Here the df inside lambda refers to the sud df containging only totalbill and tip
print(df)
print()

#Using vectorise method(faster and simpler)

vectorfunc = np.vectorize(quality)  #  Vector function Returns a Series object
print(vectorfunc, type(vectorfunc))
df["Quality2"] = vectorfunc(df["total_bill"], df["tip"])
print(df)
print()

#Shorthand  =>  np.vectorise(quality)(df[ef], df[eff])