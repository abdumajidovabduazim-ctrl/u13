class Person:
    def init(self,ism,familiya):
        self.ism=ism
        self.familiya=familiya
    def get_info(self):
        return f"{self.ism},{self.familiya}"
class Talaba(Person):
    def init(self,ism,familya,yosh):
        super().init(ism,familya)
        self.ism=ism
        self.familya=familya
        self.yosh=yosh
        self.fanlar=[]
    def get_info(self):
        return f'Talaba {self.ism},{self.familiya},{self.yosh},Fanlar:{self.fanlar}'
    def fanga_yozil(self,fan):
        if isinstance(Fan,fan):


        else:
            print('xato')

    def remove_fanlar(self,fan):
        if fan in self.fanlar:
            self.fanlar.remove(fan)
        else:
            print('topilmadi fan')
        self.fanlar.append(fan)

class Fan:
    def init(self,name):
        self.name=name
    def get_info(self):
     return f'fan:{self.name}'
class Foydalanuvchi(Person):
    def init(self,login,parol):
        self.login=login
        self.parol=parol
    def get_info(self):
        return f'foydalanuvchi{self.login}va{self.parol}'

class Profesr(Person):
    def init(self,tajriba):
        self.tajriba=tajriba
    def get_info(self):
        return f'Profesr:{self.tajriba}'

class Sotuvchi(Person):
    def init(self,product,ish_joyi):
        self.product=product
        self.ish_joyi=ish_joyi
    def get_info(self):
        return f'Sotuvchi:{self.product},{self.ish_joyi}'

class Mijoz(Person):
    def __init__(self,product_name,money):
        self.product_name=product_name
        self.money=money

    def get_info(self):
        return f'Mijoz:{self.product_name},{self.money}'

