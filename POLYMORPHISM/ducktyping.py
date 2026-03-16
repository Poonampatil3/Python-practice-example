class duck:
    def walk(self):
        print("thapak thapak thapk")

class horse:
    def walk(self):
        print("gallop gallop gallop")

def myfunction(obj):
    obj.walk()

d = duck()
myfunction(d)  # Output: thapak thapak thapk

h = horse()
myfunction(h)  # Output: gallop gallop gallop