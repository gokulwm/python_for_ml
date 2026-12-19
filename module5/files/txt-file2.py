with open("student.txt", "r") as file:
    print(file.read(5))
    print(file.tell())
    print(repr(file.readline()))
    print(file.tell())
    print(file.readline())
    print(file.readlines)
    print(file.seek(0))
    print(file.read)