from array import*

stud_roll = array('i',[10,20,30,40,50])

n = len(stud_roll)
i = 0

while (i<n):
    print(stud_roll[i])
    i+=1

print("array after pop")
stud_roll.pop(2)  # Remove element at index 2 (30)
n = len(stud_roll)
i = 0
while (i<n):
    print(stud_roll[i])
    i+=1