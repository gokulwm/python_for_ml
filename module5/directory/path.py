import json
import os

#run this by dir in module5
#absolute path
with open("D:/python_pgm/Python_for_ML/students.json", "r") as file:
    print(json.load(file))

#Relative path
with open("../students.json", "r") as file:
    print(json.load(file))


print(os.getcwd())#prints current python working directory where this file is executed
os.chdir("D:\\python_pgm\\Python_for_ML\\module5\\directory")
print(os.getcwd(), type(os.getcwd()))