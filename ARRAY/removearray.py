from array import*

stud_roll = array('i',[1,2,3,4,5]) 

n = len(stud_roll)
i = 0

while i < n:
    print(stud_roll[i])
    i+=1

print("after removing an element")
stud_roll.remove(3)

n = len(stud_roll) 
i = 0 
while i < n:
    print(stud_roll[i])
    i+=1