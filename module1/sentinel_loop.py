total = 0
count = 0
num = int(input("Enter a number (-1 to stop): "))

while num != -1:
    total += num
    count += 1
    num = int(input("Enter a number (0 to stop): "))

print(f"Total:{total}, count : {count}")