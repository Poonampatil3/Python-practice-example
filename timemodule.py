# ctime
from time import time, ctime, localtime
epoch = time()
print(epoch)

et = ctime(epoch)
print(et)

print(ctime())

# localtime
from time import time, ctime, localtime

stobj = localtime()
print(stobj.tm_mday,end = "/")
print(stobj.tm_mon, end = "/")
print(stobj.tm_year)

print(stobj.tm_hour, end = ":")
print(stobj.tm_min, end = ":")
print(stobj.tm_sec)