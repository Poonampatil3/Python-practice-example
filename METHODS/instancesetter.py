class Mobile:
    def __init__(self):
        self.model = "Realme X"

    def set_model(self):
        self.model = "Realme X2 Pro"  # changing the value of model using instance method

realme = Mobile()
print("Before setting model:", realme.model)  # printing the model before changing it

print("After setting model:", realme.set_model())  # calling instance method to change the model and printing the new model

realme.set_model()
print(realme.model)  # printing the model after changing it using instance method