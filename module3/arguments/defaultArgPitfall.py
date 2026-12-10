def test1(value, number=10):
    number += 5
    return number

def test2(value, numbers=[]):
    numbers.append(value)
    return numbers

print(test1(90))
print(test2(90))
print(test1(22))
print(test2(22))