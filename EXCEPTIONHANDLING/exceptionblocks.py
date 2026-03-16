a = 10
b = 0
try:
    d = a / b
    print(d)
    print("try block executed successfully")

except ZeroDivisionError:
    print("Error: Division by zero is not allowed.")

else:
    print("Inside else")

finally:
    print("Inside finally")

print("Rest of the code")