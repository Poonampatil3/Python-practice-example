def decor1(num):
    def inner():
        b = num()
        multi = b * 2
        return multi
    return inner

def decor2(num):
    def inner():
        a = num()
        add = a + 50 
        return add 
    return inner

@decor1
@decor2

def num():
    return 20 
num = decor1(decor2(num()))
print(num())