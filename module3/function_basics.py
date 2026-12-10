"""Task 1 — Multiple return values

Write a function that accepts three numbers and returns:
- Their sum
- Their average
- Their maximum
Print all three returned values separately."""

def task1(n1, n2, n3):
    sum = n1 + n2 + n3
    ave = sum / 3
    #also can be calculated using builtin function max => maximum = max(n1, n2, n3)
    if n1 > n2:
        if n1 > n3:
            max = n1
        else:
            max = n3
    else:
        if n2 > n3:
            max = n2
        else:
            max = n3
    return sum, ave, max

add, ave, max = task1(1, 2222, 33)
print(add, ave, max)

"""Task 2 — Early return

Write a function check_number(n):
- If n is negative, return "Negative".
- If n is zero, return "Zero".
- Otherwise, return "Positive".
Do not use elif if you can implement it cleanly with early returns."""

def check_number(n):
    if n < 0:
        return "Negative"
    if n == 0:
        return "Zero"
    return "Positive"