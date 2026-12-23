import numpy as np


#Generating random numbers
np1 = np.random.rand(1, 2)  #Uniformly distributed numbers between [0, 1)  no of args represents the size of the matrix
print(np1)
print()

np2 = np.random.randn(3, 3)  #standard normal distribution
print(np2)
print()

np3 = np.random.randint(2, 90, (2, 4))  #start, end(exclusive), size
print(np3)
print()

np.random.seed(42)  #used to reproduce the same random number, based on the seed value, 42 is an arbitrary value
np4 = np.random.rand(4)
print(np4)
print()


#sSome other methods
np5 = np.random.randn(4, 6)
print(np5)
print()
np6 = np5.reshape(2, 12)  #reshaping has to be done according to the number of elements, no less space or more space  wrong ones=>(6, 6)
print(np6)
print()

print(np6.shape)
print(np6.dtype)
print(np3.dtype)
print()
print(np3)
print(np3.max())
print(np3.min())
print(np3.argmax())#return index as per the order in linearly though it is arranges in some shape
print(np3.argmin())