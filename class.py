# example 1
class Myclass(object):
    def show(self):
        print("I am a method")

x = Myclass()
x.show()  

# example 2

class Mobile:
    def __init__(self, m):
        self.model = m

    def show_model(self,p):
        price = p
        print("Model: ", self.model, "Price: ", price)

realme = Mobile("Realme 10 Pro")
realme.show_model(20000)
print(id(realme))
print()


redmi = Mobile("Redmi Note 12 Pro")
redmi.show_model(25000)
print(id(redmi))
print()