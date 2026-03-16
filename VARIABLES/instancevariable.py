class Mobile:
    def __init__(self):
        self.model ="Realme X "  # Instance variable

    def show_model(self):
        print(self.model)  # Accessing instance variable inside method

realme = Mobile()  # Creating an object of the class
redmi = Mobile()  # Creating another object of the class
geek = Mobile()  # Creating another object of the class

print(realme.model)  # Accessing instance variable from outside the class
print(redmi.model)  # Accessing instance variable from outside the class
print(geek.model)  # Accessing instance variable from outside the class
print()

redmi.model = "Redmi 7s"  # Modifying the instance variable for redmi object
print(redmi.model) # Calling the method to display the modified model for redmi object
print(realme.model) # Calling the method to display the model for realme object
print(geek.model) # Calling the method to display the model for geek object
print()