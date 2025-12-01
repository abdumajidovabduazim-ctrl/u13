

balans = 1000

davom = "ha"
while davom == "ha" and balans > 0:
    print(f"\nHozirgi balans: ${balans}")
    summa = float(input("Qancha pul yechmoqchisiz? $"))

    if summa <= balans:
        balans -= summa
        print(f"Pul yechildi. Qolgan balans: ${balans}")
    else:
        print("Balansda yetarli mablag‘ yo‘q!")


    if balans > 0:
        davom = input("Davom etasizmi? (ha/yo'q): ")
    else:
        print("Balans tugadi!")

print("mufaqiyatli tugadi!")




maqsad = 10000
jami = 0
kun = 0

while jami < maqsad:
    qadam = int(input("Bugun necha qadam yurdingizz? "))
    jami += qadam
    kun += 1
    print(f"Jami hozircha: {jami} qadam")

print(f"\nSiz {kun} kunda {maqsad} qadam maqsadga yetdingiz! 🎉")



target=5000000
jamgarma=0
kunn=0
while jamgarma<target:
    miqdor=int(input("Qancha qoshmoqchisiz"))
    jamgarma+=miqdor
    kunn+=1
print(f"Hozircha jami:({jamgarma} so'm) bilan erishdingiz!")
print(f"/n Maqsadga {kunn} kunda ({jamgarma} som ) Bilan erishdingiz")
#4,6,7 qoldi