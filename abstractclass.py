from abc import ABC, abstractmethod

class Father(ABC):
    @abstractmethod
    def disp(self):
        pass

    def show(self):
        print('concrete method')

class Son(Father):
    def disp(self):
        print("child class")
        print('abstract method implemented')

S = Son()
S.disp()
S.show()