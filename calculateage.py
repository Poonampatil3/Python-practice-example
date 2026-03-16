from datetime import date

dob = date(1995,11,15)

today = date.today()

age = today.year - dob.year - ((today.month, today.day) < (dob.month, dob.day))

print(age)

print(2 - False)
print(2 - True)