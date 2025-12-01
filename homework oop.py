class Avto:
    def __init__(self, model, km, rang, karobka, narx):
        self.model = model
        self.km = km
        self.rang = rang
        self.karobka = karobka
        self.narx = narx
    def update_km(self,km):
        self.km=km

    def get_info(self):
        return f"Mashina modeli: {self.model}, Probegi: {self.km}, Rangi: {self.rang}, Karobkasi: {self.karobka}, Narxi: {self.narx}"
s1 = Avto("Cobalt", 15000, "oq", "avtomat", 11000)
s1.update_km(20000)
print(s1.get_info())



class Avtosalon:
    def __init__(self, name_salon,adres,cars):
        self.name_salon=name_salon
        self.adres=adres
        self.cars=cars
    def get_info(self):
        return f'Avtosalon nomi {self.name_salon},Manzil:{self.adres},Sotuvdagi moshinalar:{self.cars}'

cars1=Avtosalon("TASHKENT AVTO",'YUNUSOBOD','MALIBU,GENTRA,TRACKER 2,ONIX')
print(cars1.get_info())