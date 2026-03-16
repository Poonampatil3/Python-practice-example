from datetime import datetime

dt = datetime.today()
print(dt)
print(type(dt))
print()

newd1 = dt.strftime("%B/%D/%Y")
print(newd1)
print(type(newd1))
print()

newd2 =dt.strftime("%d/%b/%y")
print(newd2)
print()

newd3 = dt.strftime("%d-%m-%y")
print(newd3)
print()

newt1 = dt.strftime("%H:%M:%S")
print(newt1)
print()

newt2 = dt.strftime("%I:%M:%S %p")
print(newt2)
print()