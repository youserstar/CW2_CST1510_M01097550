class Student :
    def __init__(self,name,MISIS,mark):
        self.name = name
        self.MISIS = MISIS
        self.mark = mark

    def result(self):
            if (self.mark > 40):
                return 'Pass'
            else:
                return 'Fail'
    def __str__(self):
            return f'{self.name} , {self.MISIS} , {self.mark})'

class PGstudent :
    def __int__(self, name, MISIS, mark):
        super().__init__(name, MISIS, mark)
        self.__mark = mark


std1 = Student("Youser","m01097550",99)

print("name = ", std1.name)
print(std1)
result = std1.result()
print('Students result is ' , result)