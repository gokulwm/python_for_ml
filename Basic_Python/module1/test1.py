
n = int(input("Enter any Number : "))

for i in range(2, n):
    if n % i == 0:
        print("The number is not a prime")
        break;
else:
    print("Number is a prime")

n = int(input("Enter a number : "))
rev = 0
while n > 0:
    rev = rev * 10 + n % 10
    n = n // 10
print(f"The reversed number : {rev}")


n = 5
for i in range(1, 6):
    for j in range(1, i+1):
        print(j, end="\t")
    print()