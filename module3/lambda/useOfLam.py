# filter and map

list1 = (map(lambda x : [x**2, x**4], [1, 2, 3, 4, 5]))
list2 = map(lambda x : x % 2 == 0, [1, 2, 3, 4, 5])#not useful as it is useful for filter in a more efficient way
print(list1, list2)
print(list(list1), list(list2))

list1 = list(filter(lambda x : x % 2 == 0, [2, 3, 45, 5, 3, 1]))
print(next(iter(list1)))#generating iterator and consuming one element from it based on request
list2 = list(filter(lambda x : x ** 22, [0, 0, 0, 3, 132]))   #as pyhton evaluates truthy and falsy value as per thr expression it gets whether true or false based on that that particular value is selected not the calculated value
print(list1, list2)

# Combining both map and filter

lis = map(lambda x : x ** 2, filter(lambda x : x % 2 == 0, [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]))
print(lis, list(lis))

"""Using map() and filter():
1. Select only numbers greater than 10.
2. Square the selected numbers.
3. Convert the final iterator into a list."""
numbers = [12, 5, 18, 7, 20, 3, 14, 9]
ans = list(map(lambda x : x ** 2, filter(lambda x : x > 10, numbers)))
print(ans)