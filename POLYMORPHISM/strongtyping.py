class duck:
    def walk(self):
        print("thapak thapak thapk")

class horse:
    def walk(self):
        print("gallop gallop gallop")

class cat:
    def talk(self):
        print("meow meow meow")

def myfunction(obj):
    if hasattr(obj, 'walk'):
        obj.walk()
    if hasattr(obj, 'talk'):
        obj.talk()

d = duck()
myfunction(d)  # Output: thapak thapak thapk

h = horse()
myfunction(h)  # Output: gallop gallop gallop

c = cat()
myfunction(c)  # No output, as cat does not have a walk method