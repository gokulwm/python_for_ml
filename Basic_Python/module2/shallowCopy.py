import copy
a = [[10, 20], [23, 90]]
b = a.copy()
print(a is b)
print(a[1] is b[1])
b[0][0] = 321
print(a)
print(b)

#deepcopy
c = copy.deepcopy(a)
print(c)
a1 = [[[12, 87], [34, 45]]]
c = copy.deepcopy(a1)
c[0][0][0] = 22
print(a1, c)