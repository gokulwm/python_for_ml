def det(a, /, b, c, *, o, l, i, p):
    pass

#det(90, 100, 23, 22, l=99, i=12, o=40) - invalid
det(90, 100, 21, o = 9, l=99, p=34, i=33)

def test(a, b, /, c, d=40, *, e, f=60):
    print(a, b, c, d, e, f)

test(10, 20, 30, e=50)
test(10, 20, c=30, d=40, e=50, f=70)
test(a=10, b=20, c=30, e=50) #invalid
test(10, 20, 30, 40, 50)  #invalid 
test(10, 20, 30, 40, e=50, f=70)