def info():
    name = input("Ismingizni kiriting: ")
    yosh = int(input("Yoshingizni kiriting: "))

    tugilgan_yil = 2025 - yosh

    print(name, "siz", tugilgan_yil, "yilda tug'ilgansiz")

info()
print()


def kv_kub():
    son = int(input("Son kiriting: "))

    kvadrat = son ** 2
    kub = son ** 3

    print("Kvadrati:", kvadrat)
    print("Kubi:", kub)

kv_kub()
