#dictionary comprehension

import copy
marks = {"Arun": 85, "Bala": 42, "Charan": 91, "Deepak": 55}
result = {name: score for name, score in marks.items() if score >= 60}
print(result)

result = {name: ("Pass" if score >= 60 else "Fail") for name, score in marks.items()}
print(result)

#set comprehension
nums = {1, 2, 2, 2, 3, 4, 5}
sqset = {num**2 for num in nums if num > 2}
print(sqset)

#list comprehension

#normal method
squares = []
for num in range(1, 6):
    squares.append(num**2)
print(squares)

#comprehension way
#squares = [num**2 for num in range(1, 6) print("hi")] this is not possible because comprehensions have some syntax fixed
print(squares)

numbers = [10, 15, 20, 25, 30]
result = [num for num in numbers if num % 2 == 0]
print(result)

#generator
squares = (num**2 for num in range(1, 6))
print(list(squares))
print(set(squares))#generators are consumable so once it is used to build a list it cant be used to build another collection