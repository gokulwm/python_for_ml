#Global variable accessing

x = 100
def dis():
    global x  #if not found raises unbound error error
    x = x + 90  
    print(x)
    return

print(x)
dis()
print(x)

#Local variable accessing

y = 1
def dis():
    #global y
    y = 90    #changes happen to global y if before line is uncommented
    y += 1
    print(y)

dis() #this dis is new dis, not related to previou dis
print(y)

z = 900
def dis():
    print(z)

dis()

#enclosing variable accessing

def outer():
    x1 = 90
    def inner():
        #x1 = x1 + 12  unbound local error same reason as given for global var accessing
        print(x1)
    inner()

outer()
#enclosed variable accessing

def outer():
    x1 = 90
    def inner():
        nonlocal x1
        x1 = x1 + 12
        print(x1)
    inner()
    print(x1) #enclosed variable is accessed and modified

outer()