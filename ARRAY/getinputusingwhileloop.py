from array import* 

stud_roll = array('i',[]) 
n = int(input("enter the number of students: ")) 
i = 0
j = 0 

while i<n:
    stud_roll.append(int(input("enter the roll number: ")))
    i+=1 

while j<len(stud_roll):
    print(stud_roll[j]) 
    j+=1
