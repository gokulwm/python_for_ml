#import numpy as np
import pandas as pd


#Creation

#From list
myarr = pd.Series(data=["Gokul", 'egkm', 'fekm'])
print(myarr, type(myarr))
print()

myarr = pd.Series(data=["Gokul", 'egkm', 'fekm'], index=["101", 102, 103]) #if length mismatch gives out exception
print(myarr)
print()

#From dict
myarr = pd.Series(data={"101": 4242, 102: "lknnl", 103: 'dlckm'})#this is possible but do know how and why
print(myarr)
print()

#print(myarr[101])#Gives error
print(myarr["101"], type(myarr["101"]), myarr.keys())
#print(myarr[0]) #Indexing becomes not possible

#Operations

country = {"Japan":100, "India":200, "Brazil":234}
series1 = pd.Series(country)
country2 = {"Tima":35, "India": 57, "lkmh": 450}
series2 = pd.Series(country2)
print(series1, series1.keys(), series1[0], series1["Japan"])  #Indexing with number is possible only if the index set doesnt have integer in it
print(series2, series2.keys(), series2[0], series2["Tima"])

#Broadcasting 

#With numbers
print(series1 + 90)
print(series2 * 52)

#With other series

print(series1 * series2)
print(series1 / series2)  # Only india is present in both series, so it only gets non nan value

print(series1.add(series2, fill_value=0))
print(series2.sub(series2, fill_value=0))
print(series2.mul(series1, fill_value=0))
print(series2.div(series1, fill_value=0))
print(series1)
print()
series1.drop("Japan", inplace=True)
print()
print(series1)