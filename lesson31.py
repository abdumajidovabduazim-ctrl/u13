class Talaba:
    def __init__(self,name,age,course):
        self.name=name
        self.age=age
        self.course=course

    def get_info(self):
        return f'Talabaning ismi {self.name}, Yoshi {self.age},Kursi {self.course} '


talaba1=Talaba('Aziz','19',2)
talaba2=Talaba('ali','17',4)
print(talaba1.get_info())
print(talaba2.get_info())
talaba1.age=20
print(talaba1.get_info())


class Teacher(Talaba):
    def __init__(self,name,age,lesson):
        super().__init__(name,age)
        self.lesson=lesson

    def get_info(self):
        return f'Ustozning ismi {self.name}, Yoshi {self.age}, Darsi {self.lesson}'

ustoz=Teacher('vali','30','matematika')
print(ustoz.get_info())

