from array import* 

stud_roll = array('i',[101,102,103,104,105,106,107])    

n = len(stud_roll)
for i in range(n):
    print(i,"=",stud_roll[i])

print("after slicing the array")
#a = stud_roll[1:4]
a = stud_roll[0:4:2]


for i in a:
    print(i)