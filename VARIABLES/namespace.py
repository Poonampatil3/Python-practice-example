class Mobile:
    fp = 'yes'

    @classmethod
    def is_fp(cls):
        print("finger print", cls.fp)  # accessing class variable inside class method

realme = Mobile()
redmi = Mobile()
geek = Mobile()

print("class FP", Mobile.fp)  # accessing class variable from outside the class using class name
print("realme FP", realme.fp)  # accessing class variable from outside the class using object name

