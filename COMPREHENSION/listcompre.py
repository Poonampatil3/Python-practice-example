lst1 = []
for i in range(20):
    if(i %2 == 0):
        if(i %3 == 0):
            lst1.append(i)
        else:
            lst1.append("Invalid")

#print(lst1)
print()

# With list comprehension

lst2 = [i if i%2==0 else "Invalid" for i in range(10)]
print(lst2)