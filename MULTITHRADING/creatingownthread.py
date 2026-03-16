# example 1
from threading import Thread

def disp(a, b):
    print("Thread Running", a, b)

for i in range(5):
    t = Thread(target=disp, args=(10,30))

    t.start()

# example 2
from threading import Thread

def disp():
    print("Child Thread")


t = Thread(target=disp)

t.start()

for i in range(5):
    print("Main Thread")