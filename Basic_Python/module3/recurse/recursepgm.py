def recurse_sum(num):
    if num == 0:
        return 0
    return recurse_sum(num // 10) + num % 10

print(recurse_sum(12345))
def iter_sum(num):
    sum = 0
    while num > 0:
        sum += num % 10
        num = num // 10
    return sum

print(iter_sum(12345))