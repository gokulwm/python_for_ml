lis1 = iter({1, 1, 3})
print(lis1)
print(next(lis1))
print(next(lis1))
#print(next(lis1)) raises stop iteration

lis12 = iter(lis1)  #returns the same iterator

numbers = [10, 20, 30]
itr = iter(numbers)
print(iter(itr) is itr)
print(next(itr))
print(next(itr))
print(set(itr))