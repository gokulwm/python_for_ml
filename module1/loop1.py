num = int(input("Enter a positive number : "))
sum = 0
fact = 1
li = [0]
for i in range(1, num+1):
    if i % 2 == 0:
        print(f"Even Number : {i}")
    
    print(f"Normal Number : {i}")
    sum += i
    fact *= i
for i in li[1::]:
    print(f"Even Number : {i}")
print(f"Sum : {sum}")
print(f"Fact : {fact}")