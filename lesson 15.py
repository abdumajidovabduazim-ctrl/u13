nom, narxi, soni = 'adrenaline', 200, 22

products = {
    'adrenaline': {'narxi': 200, 'soni': 20},
    'coca-cola': {'narxi': 10000, 'soni': 30},
    'morojniy': {'narxi': 20000, 'soni': 10},
    'non': {'narxi': 5000, 'soni': 200}
}
if nom in products.keys():
    products[nom]['soni'] += soni
else:
    products[nom] = {'narxi': narxi, 'soni': soni}

print(products)
print(products["non"]).
