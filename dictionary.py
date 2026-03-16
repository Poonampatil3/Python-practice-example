dict = {"a": 1, "b": 2, "c": 3}
print(dict)

print(len(dict))                                 # length of dictionary 

y =dict["b"]                                # access dictionary item by key
print(y) 

mydict = dict.copy()                            # copy dictionary
print(mydict)

dict["b"] = "name"
print(dict)

dict.update({"d": "jack"})                            # add item to the dictionary
print(dict) 

dict["color"] = "red"
print(dict)

dict.pop("a")                            # remove item from the dictionary
print(dict) 

del dict["b"]
print(dict)

dict.popitem()                            # remove the last inserted item from the dictionary
print(dict) 

child1 = {"e": "grape", "f": "melon"}
child2 = {"g": "papaya", "h": "kiwi", "i": "apple", "j": "banana", "k": "cherry"}

myfamily = {
    "child1": child1,
    "child2": child2
} 
print(myfamily)