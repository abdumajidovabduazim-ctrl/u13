phone = {
}

while True:

    ism = input('ism kiriting>>>')
    raqam = input('tel raqam kiritng>>>')
    answer = input("davom etamizmi? (ha, yo`q)")

    phone[ism] = raqam
    if answer.lower() == 'yoq':
        break
print(phone)
