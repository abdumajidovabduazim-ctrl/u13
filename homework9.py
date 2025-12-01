uz_to_eng={
    'oqituvchi':'teacher',
    'oquvchi':'student',
    'book':'kitob'
}
print(uz_to_eng)
eng_to_uzb={
    'teacher':"o'qituvchi",
    'student':"o'quvchi",
    'book':'kitob'
}
print(eng_to_uzb)
word = input("O'zbekcha so'zni kiriting: ")

if word in uz_to_eng:
    print(f"{word.title()} sozing inglizchasi:{uz_to_eng[word].title()}")
else:
    print('bu soz lugatta topilmadi.')
a=input("yangi soz qoshaszmi? (ha/yoq: .")
if a=='ha':
    tarjima = input('Inglizcha tarjimasini kiriting: ')
    uz_to_eng[word]=tarjima
    print("yengi soz qoshildi")

uz_to_eng={
    'oqituvchi':'teacher',
    'oquvchi':'student',
    'book':'kitob'
}
word_to_delete=input("O'chirmoqchi bolgan O'zbekcha sozni kiring:")
if word_to_delete in uz_to_eng:
     del uz_to_eng[word_to_delecte]
     print("soz mufaqqiyatli ochirildi")
else:
    print("Bunday soz topilmadi")
