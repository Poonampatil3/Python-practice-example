import os 
if os.path.isfile('student.txt'):
    f = open('student.txt')
    print('file opened')
    f.close()



else:
    print('File not found')