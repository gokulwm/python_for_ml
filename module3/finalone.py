def clean_data(nums):
    for num in nums:
        if num <= 0:
            nums.remove(num)

def square_data(nums):
    return [x**2 for x in nums]

def total(nums):
    return sum(nums)

def process_data(nums):
    clean_data(nums)
    nums = square_data(nums)
    totSum = total(nums)
    return totSum

numbers = [2, -3, 4, 0, 5]

print(process_data(numbers))