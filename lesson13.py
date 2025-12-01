matn = 'salom123'
result=list(map(lambda x:x.isalpha(),matn))
print(result)


def factorial(number):
    if number == 1:
        return 1
    else:
        return number+ actorial(number - 1)


print(factorial(5))


def sana(n):
    print(n)
    if n == 1:
        return 1
    sana(n - 1)