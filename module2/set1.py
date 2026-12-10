s1 = {2, 3, 3, 2, 1}
print(s1)
s5 = set([90, 90, 99])  #this is not a list but the list of argument to be inside the set, so dont consider as a list and question how list can be element in set
print(s5)

#set methods
s = {1, 2, 3, 1}
s.add(2)
print(s)
s.update([23, 33, 22])
print(s)
s.remove(1)
#s.remove(11)
s.discard(11)
print(s)
print(s.pop()) # returns random element

#set operations
A = {1, 2, 3, 4}
B = {3, 4, 5, 6}
print(A | B)
print(A & B)
print(A - B)
print(A ^ B)
print(A - B | B - A)

#Immutability of the elements in set
s3 = {(12, 34)}
#  s3 = {[1, 2]} error cause list is unhashable
#  s3 = {([1, 2])} error because tuple element should be hashable for using that tuple as a member of the set
print(s3)

a, *b = A
print(a)
print(b)