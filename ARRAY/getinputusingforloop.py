from array import* 

stud_roll = array('i',[]) 

n = int(input("enter the number of students: ")) 

for i in range(n): 
    stud_roll.append(int(input("enter the roll number: ")))

for i in range(len(stud_roll)):
    print(stud_roll[i])