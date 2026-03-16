a = [10,60,50,40,20]

def inc(n):
    return n+2

result = list(map(inc,a))
print(result)
print(type(result))

for i in result:
    print(i)