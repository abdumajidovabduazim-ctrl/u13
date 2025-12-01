def only_positive(func):
    def wrapper(num):
        if num<=0:
            return 'Xato:Musbat son kriting'
        return func(num)
    return wrapper
@only_positive
def square(num):
    return num**2
print(square(5))
print(square(-3))


def count_calls(func):
    func.count=0
    def wrapper(*args,**kwargs):
        func.count+=1
        print(f'chiqarildi {func.count} marta')
        return func(*args,**kwargs)
    return wrapper

@count_calls
def hello():
    print('Hello')

hello()
hello()
hello()
