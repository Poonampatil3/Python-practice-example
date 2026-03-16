# GLOBAL KEYWORD :- We can change the value of global variable inside the function using global keyword.
# syntax for it :- global variable_name 

a = 100       # outer value

# function definition
def fun():
    global a          # global keyword used
    a = 50          # inner value changed
    print(a)

    # call
fun()
print(a)