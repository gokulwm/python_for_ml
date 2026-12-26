import numpy as np

#Arithmetic operations

#Note every mathematically hypothetical value calculation do not raise error, instead, it gives warning and assigns that hypothetical value like inf, nan

#By number
#Each operation is applied to individual number in the array
#These are also called as broadcasting
arr1 = np.arange(0, 11)
print(arr1)
print()
add1 = arr1 + 1
print(add1)
sub1 = 1 - arr1  #order of operand is also important
print(sub1)
mul1 = arr1 * 5
print(mul1)
div1 = arr1 / 2
print(div1)
#The normal mathematical case of division
#We know that any number division by zero is inf and 0 / 0 is Nan, but performing these in normal python gives out exception
#but nan, inf are actually can be value in numpy array elements. in numpy array it just raises warning
div2 = arr1 / 0
print(div2)
print()

#By another numpy array
#note to perform arithmetic operation b/w two nparray, there length has to be same, otherwise we get error
#because it performs index by index arithmetic operation
arr2 = np.arange(10, 21)
print(arr1 + arr2)
print(arr1 - arr2)
print(arr1 * arr2)
print(arr1 / arr1)
print()

#Standard array methods
print(np.sin(arr1))#Sin value of all elements
print(np.sqrt(arr1 - arr2))#sqrt value of every element in that array
print(np.exp2(arr1))
print(np.log(arr2))
print()

#Some statistical method
print(arr1.sum())
print(arr1.mean())
print(arr1.var())
print(arr1.std())
print()

#Sum in 2d array
mat1 = np.arange(0, 25).reshape(5, 5)
print(mat1)
print(mat1.sum())  # Total element sum
print(mat1.sum(axis=0))  # zero represents across rows, that means column wise, which represent across rows
print(mat1.sum(axis=1))  # one represent across cols, that means row wise, which represents across col