#tuple unpacking in loops
stu = [("Gokul", 95, 23), ("Arun", 90, 32)]
for *det, det1 in stu:
    print(det, det1)
print(stu + stu, 2*stu, stu*3)

#multiple valus can be returned from a function as tuple
def calc(a, b):
    return a + b, a - b
ans = calc(10, 20)
print(ans, type(ans))

#edge case in tuplle unpacking
a, *b, c = (10, 20)
print(a, b, c)

#common methods
print(ans.count(10), ans.index(30))
print(ans[0]) #indexing is possible