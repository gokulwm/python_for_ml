"""1. Creates student.txt and writes three student names into it.
2. Closes the file.
3. Opens it again and reads its entire contents.
4. Prints the contents.
5. Opens it in append mode and adds another student.
6. Reads the file again and prints the updated contents."""

file = open("student.txt", "w")
file.writelines(["Gokul\n", "Gopi\n", "Rahul\n"])
file.close()
file = open("student.txt", "r")
strarr = file.readlines()
print(strarr)
file.close()
file = open("student.txt", "a")
file.write("Jama\n")
file.close()
file = open("student.txt", "r")
print("".join(file.readlines()))
file.close()