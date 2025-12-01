

a=int(input("Birinchi Sonni kiriting"))
b=int(input("ikkinchi sonni kiring"))

print('Yigindisi:', a+b)
print("Ayirmasi", a-b)
print('Kopaytmasi:', a*b)

if b !=0:
    print("oddiy bolish:",a/b)
    print("Butun bolish:",a//b)
    print("Qoldiqli bolish:",a%b)
else:
    print('Bolish amallari bajarilmaydi (0 ga bolinmaydi)!')
    print('Daraja kotarish:',a**b)

tugilgan_yil=int(input("Tugilgan yilingizni kiriting"))
hozirgi_yil=2025
yosh=hozirgi_yil-tugilgan_yil
print('mening yoshim:',yosh)

baho1 = float(input("1-imtihon bahosini kiriting: "))
baho2 = float(input("2-imtihon bahosini kiriting: "))
baho3 = float(input("3-imtihon bahosini kiriting: "))
jami=baho1+baho2+baho3
ortacha=jami/3
print(f"O'rtacha baho={ortacha:2f}")

ism="Ali"
yosh=20
print(f"Salom,{ism}.Sizning yoshingiz:{yosh}")

def kvadrat_hisob(tomon):
    yuza = tomon * tomon
    perimetr = 4 * tomon
    return yuza, perimetr


tomon = 6
yuza, perimetr = kvadrat_hisob(tomon)
print("Tomon =", tomon)
print("Yuza:", yuza)
print("Perimetr:", perimetr)


radius = 4

pi = 3.14

uzunlik = 2 * pi * radius

yuza = pi * radius ** 2

print(f"Aylana uzunligi: {uzunlik}")

print(f"Aylana yuza: {yuza}")

son = 123

birlar = son % 10          # 123 % 10 = 3
onlar = (son // 10) % 10   # 123 // 10 = 12 → 12 % 10 = 2
yuzlar = son // 100        # 123 // 100 = 1

yigindi = yuzlar + onlar + birlar

print(f"{yuzlar} + {onlar} + {birlar} = {yigindi}")

dollar=100
kurs=12300
som=dollar * kurs
print(f"{dollar} dollar={som} som")
