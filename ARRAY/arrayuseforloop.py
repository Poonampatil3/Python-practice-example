from array import*

stud_roll = array('f',[10.1,10.2,10.3,10.4,10.5])

for element in stud_roll:
    print(element)

n = len(stud_roll)

for i in range(n):
    print("index", i,"=", stud_roll[i]) 
