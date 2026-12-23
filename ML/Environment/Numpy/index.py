import numpy as np

arr1 = np.arange(0, 11)
print(arr1)

#Indixing and slicing is same as normal list
print(arr1[10])
print(arr1[1:5])

arr1[10] = 100 #Reassigning is also possible
print(arr1)

#Reassigning slice  Broadcasting
arr1[1:5] = 99 #Here where the concept of broadcasting comes into place, here list differs from numpy array in this broadcasting feATURE
print(arr1)
#arr1[1:5] = [12, 22]  #This is possible in normal list, but not in numpy array, as the list in right and left has to be of same length
print(arr1)


#slicing a nummpy array gives a pointer not the immutable copy of that portion
arr2 = arr1[1:5]

print(arr2)
arr2[:] = np.arange(1, 5)
print(arr1)
print(arr2)
#Can be overcomed by copy
arr2_copy = arr1[1:5].copy()
arr2_copy[:] = np.arange(11, 15)
print(arr1)#not modified as we are performing operation in the copy
print(arr2_copy)
print(arr2_copy[-1])#negative indexing is also possible


#indexing in 2-D

mat1 = np.array([[5, 10, 15], [20, 25, 30], [35, 40, 45]])
print(mat1)
print()
print(mat1[-1])
print(mat1[-1][0])
print(mat1[-1, 0]) #this kind of indexing is possible
print(mat1[1:, 1:])#this is not same as mat1[1:][1:] => this produces []



#Conditional selection - This is an important thing, because it makes tranformation of a numpy array based on certain condition

arr = np.arange(0, 11)
bool_arr = arr < 4 #This returns an numpy array of boolean and it represent whether the value at individual index are as per the condition(true if valid, false if otherwise)
print(bool_arr, type(bool_arr), bool_arr.dtype)

#This bool array is used to tranfer the numarray
ans = arr[bool_arr]
print(ans)

#Shorthand
ans = arr[arr > 4]
print(ans)