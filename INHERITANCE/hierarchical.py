class father:
    def __init__(self):
        print("father class constructor")
    def showf(self):
        print("father class method")

class son(father):
    def __init__(self):
        super().__init__()
        print("son class constructor")
    def shows(self):
        print("son class method")

class daughter(father):
    def __init__(self):
        super().__init__()
        print("daughter class constructor")
    def showd(self):
        print("daughter class method")

s = son()
s.showf()  # Inherited from father class
s.shows()  # Defined in son class
