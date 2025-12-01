balance = 1000

while balance > 0:
    try:
        print(f"\nBalansingiz: ${balance}")
        amount = int(input("Qancha pul yechmoqchisiz? "))


        if amount <= 0:
            print(" Noto‘g‘ri summa! Musbat son kiriting.")
            continue

        if amount > balance:
            print(" Balansda yetarli mablag‘ yo‘q.")
            continue

        balance -= amount
        print(f" Pul yechildi. Qolgan balans: ${balance}")

        davom = input("Yana pul yechmoqchimisiz? (ha/yo‘q): ").lower()
        if davom != "ha":
            print(" Mufaqiyatli yechildi")
            break

    except ValueError:
        print(" Iltimos, faqat son kiriting (masalan: 100).")


if balance == 0:
    print("Balansingiz tugadi!")

    total = 0

    while True:
        try:
            item = input("Mahsulot narxini kiriting yoki 'stop' deb yozing: ")

            if item.lower() == "stop":
                break

            total += int(item)

        except ValueError:
            print(" Iltimos faqat son kiriting!")

    print(f"Umumiy summa: {total} so'm")

goal = 10000
kun = 0

while goal >= 0:
     try:
      qadam = int(input(f'{kun+1} - kun yurgan qadamingizni kiriting>>>'))
      goal -= qadam
      kun+=1
     except ValueError:
      print(f"Iltimos faqat son kiriting ")

print(f'siz 10000 qadamlik maqsadingizni {kun} kunda bajardingiz')




target = 5_000_000
balance = 0
kun = 0

while balance < target:
    try:
     qoshish = int(input("Qancha pul qo‘shmoqchisiz? "))

     balance += qoshish
     kun += 1

     print(f" Jami yig‘ilgan: {balance} so‘m")
    except ValueError:
     print(f"Iltimos son kiring")

print(f"\n Tabriklaymiz! Siz {target} so‘mlik jamg‘armaga {kun} kunda erishdingiz!")





