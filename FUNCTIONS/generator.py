# EXAMPLE1 
# # def disp(a,b):
#     yield a
#     yield b

# result = disp(10,20)
# print(result)
# print(type(result))

# print(next(result))
# print(next(result))

# EXAMPLE2
def show(a,b):
    while a<=b:
        yield a
        a+=1

result = show(1,6)
print(result)
print(type(result))

print(next(result))
print(next(result))

for i in result:
    print(i)
