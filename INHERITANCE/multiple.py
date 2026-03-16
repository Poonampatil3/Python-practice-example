class father:
    def __init__(self):
        super().__init__()  # Call the constructor of the next class in the MRO (mother)    
        print("father class constructor")
    def showf(self):
        print("father class method")

class mother:
    def __init__(self):
        super().__init__()  # Call the constructor of the next class in the MRO (object)
        print("mother class constructor")
    def showm(self):
        print("mother class method")

class son(father, mother):
    def _init__(self):
        super().__init__()  # Call the constructor of the first parent class (father)
        print("son class constructor")
    def shows(self):
        print("son class method")

s = son()
s.showf()  # Inherited from father class
s.showm()  # Inherited from mother class
s.shows()  # Defined in son class
