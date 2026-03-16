# class Add:
#     def result(self, a, b):
#         print("Addition is: ", a + b)

# class Multi(Add):
#     def result(self, a, b):
#         print("Multiplication is: ", a * b)

# m = Multi()
# m.result(20, 30)

# a = Add()
# a.result(20, 30)

# Method with super() method 
class Add:
    def result(self, a, b):
        print("Addition is: ", a + b)

class Multi(Add):
    def result(self, a, b):
        super().result(20, 40)  # Call the method from the parent class
        print("Multiplication is: ", a * b)

m = Multi()
m.result(20, 30)

