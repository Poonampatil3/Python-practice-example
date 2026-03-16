add = lambda X , Y : X + Y
print(add(30,20))

add_sub = lambda X , Y : (X + Y, X - Y)
a, s = add_sub(30,20)

print(a)
print(s)