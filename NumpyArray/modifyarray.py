from numpy import*

stud_roll = array([101,102,103,104,105,106,107])
stud_roll[0] = 100
n = len(stud_roll)

for i in range(n):
    print('index', i , "=" ,stud_roll[i])
