from abc import ABC, abstractmethod

class Animal(ABC):              # abstract class
    @abstractmethod
    def sound(self):            # abstract method
        pass

class Dog(Animal):                # It implements the method.x
    def sound(self):
        print("Woof")

d = Dog()
d.sound()  # Woof