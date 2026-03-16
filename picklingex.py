import pickle
class Student:
    def __init__(self, name, roll, address):
        self.name = name
        self.roll = roll
        self.address = address

    def disp(self):
        print(f"Name: {self.name}, Roll: {self.roll}, Address: {self.address}")

with open('student.dat', 'wb') as f:
    stu1 = Student('vaibhav', 101,'Bhusawal')
    pickle.dump(stu1, f)
    print('pickling done!!')