
def outer():
    count = 0
    def increment(num):
        nonlocal count
        print(f"Before Updation : {count}")
        count += num
        return count
    return increment

counter1 = outer()
print("After updation: ", counter1(20))
print("After updation: ", counter1(22))

counter2 = outer()#individual closures
print("After updation: ", counter2(11))

#Identifying closures

print(counter1.__closure__, type(counter1.__closure__))  #gives the tuple of elements present with the address gets printed
print(outer.__closure__)#If no closure is present returns None

#to access elements in the closure use indexing and cell_contents attribute

print(counter1.__closure__[0], type(counter1.__closure__[0]))
print(counter1.__closure__[0].cell_contents)#prints the current state of that element whic is x with 42


def multiplier(n):
    def innermulti(num): 
        return num*n  #can retain parameter of outer function because that is also enclosing variable
    return innermulti

double = multiplier(2)
triple = multiplier(3)

print(double(5))
print(triple(10))


#Bank management using closures

def bank(initial_balance):
    balance = initial_balance
    def withdraw(amount):
        nonlocal balance
        if amount > balance:
            return 0
        balance -= amount
        return amount
    def deposit(amount):
        nonlocal balance
        balance += amount
    def check_balance():
        return balance
    return withdraw, deposit, check_balance

take, put, check = bank(10000) #all three functions share the common enclosing variables so accessing and modifying in one function is visible to other functions also
#no function can directly access balance, so this is a form of encapsulation also
print(take(9000), check())
print(put(90000909), check())
print(check())