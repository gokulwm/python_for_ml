class stu:
    s1 = 90
    _s2 = 22
    ___s3 = 222 #two or more underscore
    s3 = 56
    def __sh(self):
        print("From stu")

class chi(stu):
    ___s3 = 965
st1 = stu()
print(st1.s1)
print(st1._s2)
#print(st1.___s3)
print(stu._stu___s3)  #name mangling
print(st1.s3)
#st1.__sh()
st1._stu__sh()

c1 = chi()
print(c1._stu___s3)
print(c1._chi___s3)