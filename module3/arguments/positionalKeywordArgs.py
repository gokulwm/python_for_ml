def display(a, b=20, c=30):
    print(a, b, c)

display(10)
display(10, 40)
display(10, c=50)
#display(b=40, a=10, b = 90) - syntax error
"""display(10, a=20)
display(10, 20, b=30) """ # type error as a and b are already assigned using postional argument