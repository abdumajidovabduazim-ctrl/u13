class Compyuter:
    def __init__(self,brand,model,price):
        self.brand=brand
        self.model=model
        self._price=price

    def get_price(self):
        return self._price

    def set_price(self,new_price):
        if new_price<0:
            raise ValueError('notogri malumot')
        self._price=new_price

c1=Compyuter('asus','17',500)
s2=Compyuter('macbook','air',12000)
print(c1)
def __eq__(self,other):
        if not isinstance(other,Compyuter):
            return False
        return self._price == other._price


def __repr__(self):
    return f"Compyuter(brand='{self.brand}', model='{self.model}', price={self._price})"


class Factory:
    total_factories=0
    def __init__(self,name):
        self.name=name
        self.products=[]
        self.count=0
        Factory.total_factories+=1

    def add_product(self,product):
        if not isinstance(product,Compyuter):
            raise TypeError('faqat Compyuter qoshilsin')
        self.products.append(product)
        self.count+=1

    def list_products(self):
        print(f'Zavoddagi products>>{self.products}')

    @classmethod
    def get_total_factories(cls):
        return cls.total_factories


comp1=Compyuter('asus','17pro',650)
factory1=Factory('Factory 1')
factory1.add_product(comp1)
print(f'Jami factorylar soni{Factory.get_total_factories()}')
print(comp1)



