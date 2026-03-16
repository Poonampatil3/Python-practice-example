# Single Inheritance

class father:
    money = 10000

    def show(self):
        print("parent class instace method")

    @classmethod
    def showmoney(cls):
        print("parent class class method:",cls.money)
    
    @staticmethod
    def stat():
        print("parent class static method")
class son(father):
    def disp(self):
        print("child class instance method")

s = son()
s.disp()
s.show()
s.showmoney()
print()
f = father()
f.show()
f.showmoney()
f.stat()

