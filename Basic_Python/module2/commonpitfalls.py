lis = [1, 2, 3, 4, 5]
for li in lis:
    print(li)
    if li == 3:
        lis.remove(3)

# to overcome this we can use i) traverse in a copy list, ii) iterate from backward iii)use comprehension
print()
for li in lis:
    print(li)
    if li == 4:
        lis.append(6)
#appending at last works fine unless the positon of apopending is strictyly greater than iterators position