from abc import ABC, abstractmethod

class father(ABC):
    @abstractmethod
    def disp1(self):
        pass
    
    @abstractmethod
    def disp2(self):
        pass 

class child(father):
    def disp1(self):
        print("child class")
        print('abstract method implemented')

class Grandchild(child):
    def disp2(self):
        print("child class")
        print('abstract method implemented')

gc = Grandchild()
gc.disp1()
gc.disp2()


