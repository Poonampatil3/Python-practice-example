# Instance method with parameter
class Mobile:
    def __init__(self):  # constructor method
        self.model = "Realme X"

    def show_model(self):      # Instance method
        print("Model:", self.model)

realme = Mobile()
realme.show_model()  # calling instance method using object name

# Instance method without parameter
class Mobile:
    def __init__(self):  # constructor method
        self.model = "Realme X"
        
    
    def show_model(self,p): # Instance method
        self.price = p      
        print("Model:", self.model, "Price:", self.price)

realme = Mobile()
realme.show_model(15000)  # calling instance method using object name and passing price
