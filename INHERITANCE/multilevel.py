class father:
    def __init__(self):
        print("father class constructor")

    def showf(self):
        print("father class method")

class son(father):
    def __init__(self):
       print("son class constructor")

    def shows(self):
        print("son class method")

class grandson(son):
    def __init__(self):
        super().__init__()  # Call the son class constructor
        print("grandson class constructor")

    def showg(self):
        print("grandson class method")

g = grandson()
g.showf()  # Inherited from father class
g.shows()  # Inherited from son class
g.showg()  # Defined in grandson class