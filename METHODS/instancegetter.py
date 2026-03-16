class Mobile:
    def __init__(self):
        self.model = "Realme X"

    def get_model(self):
        return self.model
    
realme = Mobile()
m = realme.get_model()  # calling instance method using object name and storing the return value in variable m
print("Model:", m)  # printing the model using the variable m