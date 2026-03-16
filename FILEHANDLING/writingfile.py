# write
f = open('student.txt', mode = 'w')
n = f.write('Bye')

f.close()

# writeline
f = open('student.txt', mode = 'w')
lst = ['vaibhav\n','sumit\n','rani\n','raj\n']

f.writelines(lst)
f.close()
print('Success')