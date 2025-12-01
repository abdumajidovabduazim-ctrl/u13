nol=0
with open('numbers.txt', 'r') as f:
    for i in f.read():
        if i=='0':
            nol+=1
            print(f' faylds nol soni {nol} marta uchradi')
