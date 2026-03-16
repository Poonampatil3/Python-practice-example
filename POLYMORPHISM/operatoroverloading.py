class A:
    def __init__(self,x):
        self.x = x
    def __add__(self, other):
        return self.x + other.x 
    
class B:
    def __init__(self,x):
        self.x = x
    
a = A(10)
b = B(20)
print(a+b)  

# a = A("Hello")
# b = B("World")
# print('Hello' + 'World')

10+20
'a' + 'b'
a+b