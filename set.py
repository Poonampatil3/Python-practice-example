set = {"apple", "banana", "cherry"}
print(set)

print(len(set))                                 # length of set 

print("banana" in set)                        # check if "banana" is in the set
print("banana" not in set)                    # check if "banana" is not in the set

set.add("orange")                            # add item to the set
print(set)  

set.remove("banana")                     # remove item from the set
print(set)

set1 = {"grape", "melon"}
set2 = {"papaya", "kiwi", "apple", "banana", "cherry"}
set3 = set1.union(set2)                       # union of two sets 
print(set3) 

thisset = {"apple", "banana", "cherry"} 
fruits = {"banana", "cherry", "kiwi"}
thisset.update(fruits)                           # update the set with the union of thisset and fruits
print(thisset) 

thisset1 = {"apple", "banana", "cherry"}
fruits1 = ["banana", "cherry", "kiwi"]        # update the set with the union of thisset1 and fruits1
thisset1.update(fruits1)

thisset1.discard("banana")                     # remove item from the set if it is present
print(thisset1) 

thisset1.remove("cherry")                     # remove item from the set, raises KeyError if not present
print(thisset1)

x = frozenset({"apple", "banana", "cherry"})     # create a frozenset
print(x)
print(type(x))
