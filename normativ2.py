ismlar=[]
ismlar.append("Laziz")
ismlar.append("Aziz")
# print(ismlar)
ismlar[0]="Azim"
# print(ismlar)
# del ismlar[0] del funksiya
# ismlar.remove("Azim") bu qiymat
# ismlar.pop(0) yulib oladi va index boyicha
# print(ismlar)

# yaqinlar = ismlar.copy()
# print(yaqinlar)
# yaqinlar.sort()
# print(yaqinlar)
# numbers=list(range(1, 101))
# numbers.reverse()
# print(numbers)
# first_10=numbers[:10]
# o_10 = numbers[len(numbers)//2:len(numbers)//2+10]
# end_10=numbers[-10:]
# print(first_10)
# print(o_10)
# print(end_10)
sonlar=tuple(range(1,11))
print(sonlar)
print(sonlar[3:7])
sonlar = list(sonlar)
sonlar[0]=10
sonlar = tuple(sonlar)
print(sonlar)
