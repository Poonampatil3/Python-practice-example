# without paramenter
class Mobile:
    def __init__(self):
        self.model = "Default Model"

    def show_model(self):
        print("Model: ", self.model)

realme = Mobile()
realme.show_model()

# with parameter
class Mobile:
    def __init__(self, m, v=50):
        self.model = m
        self.volumn = v

    def show_model(self,p):
        price = p
        print("Model: ", self.model, "and prices:", price)
        print("volumn: ", self.volumn)

# passing argument to constructor
realme = Mobile("Realme 10 Pro", 70)

# Accessing method from outside class
realme.show_model(20000)