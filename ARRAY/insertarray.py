from array import*

stud_roll = array('i',[101,102,103,104,105])
n = len(stud_roll)
i = 0 
while (i<n):
    print(stud_roll[i])
    i+=1

print("array after insert")
stud_roll.insert(2,106)
stud_roll.insert(4,107)
stud_roll.insert(6,108)
n = len(stud_roll)
i = 0
while (i<n):
    print(stud_roll[i])
    i+=1