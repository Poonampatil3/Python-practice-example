def add(x,**num):
    z = x + num['a'] + num['b']
    print("Addition:", z)

add(20, a=2, b=4)