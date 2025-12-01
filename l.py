

sonlar = [1, 2, 3, 4, 5, 6, 7]

def yigindi(sonlar: list) -> int:
    total=0
    for i in sonlar:
        total+=i
        return  total


y = yigindi(sonlar)
print(y) # 28
