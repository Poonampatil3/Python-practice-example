class Student:
    def __init__(self, name, marks):
        self.name = name  # Private attribute
        self.__marks = marks    # Private attribute

    def get_marks(self):
        return self.__marks

    def set_marks(self, marks):
        self.__marks = marks

S1 = Student("John", 85)
print(S1.name)
print(S1.get_marks())  # Output: 85                                