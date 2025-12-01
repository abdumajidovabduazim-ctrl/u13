from abc import ABC, abstractmethod

class Compyuter(ABC):
    total_compyuters=0

    def __init__(self, brand, model, year, price):
        self.brand = brand
        self.model = model
        self.year = year
        self.price = price
        Compyuter.total_compyuters+=1

    @abstractmethod
    def display_info(self):
        pass

    @classmethod
    def get_total_comyuters(cls):
        return cls.total_compyuters



class Monoblock(Compyuter):

    def __init__(self, brand, model, year, price,screen_size):
        super().__init__(brand,model,year,price)
        self.screen_size=screen_size

    def display_info(self):
        print(f'Monoblock{self.brand} {self.model} yili{self.year} ekran{self.screen_size},narxi{self.price}')


class Notebook(Compyuter):
    def __init__(self, brand, model, year, price,battery_life):
        super().__init__(brand,model,year,price)
        self.battery_life=battery_life

    def display_info(self):
     print(f'Notebook{self.brand},{self.model},Yili:{self.year},Batareya {self.battery_life} soat,NARXI:{self.price}')

m=Monoblock('asus','17','2020','500000','12.5')
m.display_info()
n=Notebook('apple','pro','2018','20000','87')
n.display_info()
print("Xamma kompyuterlar:",Compyuter.get_total_comyuters())