from array import* 

stud_roll = array('i',[101,102,103,104,105])
array = array('i',[106,107,108])

n = len(stud_roll) 
i = 0

while (i<n):
    print(stud_roll[i])
    i+=1 

print("after extending the array")
stud_roll.extend(array)

n = len(stud_roll) 
i = 0

while (i<n):
    print(stud_roll[i])
    i+=1