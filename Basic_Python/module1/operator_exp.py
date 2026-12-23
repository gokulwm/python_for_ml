name = input("Enter you Name : ")
m1 = int(input("Enter Mark 1 : "))
m2 = int(input("Enter Mark 2 : "))
m3 = int(input("Enter Mark 3 : "))
m4 = int(input("Enter Mark 4 : "))
m5 = int(input("Enter Mark 5 : "))


if not 0 <= m1 <= 100 or not 0 <= m2 <= 100 or not 0 <= m3 <= 100 or not 0 <= m4 <= 100 or not 0 <= m5 <= 100:
    print("Invalid Mark")
else:
    total = (m1 + m2 + m3 + m4 + m5)
    average = total / 5
    result = "Not Allocated"
    if(m1 < 35 or m2 < 35 or m3 < 35 or m4 < 35 or m5 < 35):
        result = "Fail"
    else:
        if 90 <= average <= 100:
            result = "A"
        elif 80 <= average <= 89:
            result = "B"
        elif 70 <= average <= 79:
            result = "C"
        elif 60 <= average <= 69:
            result = "D"
        elif 50 <= average <= 59:
            result = "E"
        else:
            result = "Pass"
    print("-------RESULT------")
    print(f" Name : {name} \n Total Mark : {total}/500 \n Average : {average:.2f} \n Result : {result}")