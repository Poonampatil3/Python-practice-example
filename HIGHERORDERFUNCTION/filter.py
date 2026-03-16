a = [10,60,50,40,20,65,75,70,80,85]

def high_marks(n):
    if n>=60:
        return True
    
result = list(filter(high_marks,a))
print(result)
print(type(result))
for i in result:
    print(i)