# Static method without parameter
class Mobile:

    @staticmethod       
    def show_model(m,p):
        model = m
        price = p
        print("Model: ", model, "Price:", price)

realme = Mobile()
Mobile.show_model("Realme X", 15000)  # calling static method using class name and passing model and price