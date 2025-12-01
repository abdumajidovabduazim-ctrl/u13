import logging

# Logging sozlash
logging.basicConfig(level=logging.INFO, format='%(levelname)s: %(message)s')

# Decorator yaratish
def log_decorator(level=logging.INFO):
    def decorator(func):
        def wrapper(*args, **kwargs):
            try:
                result = func(*args, **kwargs)
                # Agar result int bo'lsa, logga yozish
                if isinstance(result, int):
                    logging.log(level, f"{func.__name__} -> {result}")
                return result
            except Exception as e:
                logging.error(f"Xatolik: {e}")
                raise
        return wrapper
    return decorator

# Computer class
class Computer:
    def __init__(self, brand, model, year, price):
        self.brand = brand
        self.model = model
        self.year = year
        self.price = price

    @log_decorator(logging.INFO)
    def display_info(self):
        return f"{self.brand} {self.model} ({self.year}), Narxi: {self.price}$"

# Factory class
class Factory:
    total_factories = 0

    def __init__(self, name):
        self.name = name
        self.products = []
        Factory.total_factories += 1

    @log_decorator(logging.INFO)
    def add_product(self, product):
        if not isinstance(product, Computer):
            logging.error("Mahsulot Computer turi emas!")
            return
        self.products.append(product)

    @log_decorator(logging.INFO)
    def get_total_products(self):
        return len(self.products)

    @classmethod
    @log_decorator(logging.INFO)
    def get_total_factories(cls):
        return cls.total_factories

# Test
p1 = Computer("Lenovo", "ThinkPad", 2021, 900)
p2 = Computer("Lenovo", "ThinkBook", 2022, 800)

factory1 = Factory("Factory 1")
factory2 = Factory("Factory 2")

factory1.add_product(p1)
factory2.add_product(p2)

print(p1.display_info())
print(p2.display_info())

print("Factory1 mahsulotlar soni:", factory1.get_total_products())
print("Factory2 mahsulotlar soni:", factory2.get_total_products())
print("Jami factorylar:", Factory.get_total_factories())
