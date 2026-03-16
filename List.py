list = ['papaya','kiwi','apple', 'banana', 'cherry']
print(list)

print(len(list))                                 # length of list
print(list[2])                                  # access list item by index

list.sort()                            # sort the list
print(list)

list.insert(2, 'orange')                     # insert item at a specific index
print(list)

mylist = list.copy()                             # copy list
print(mylist)

list.append('orange')                    # add item to the end of the list
print(list)

list.remove('banana')                     # remove item from the list 
print(list)

print(list[:2])                            # access list items by slicing
print(list[0:])                               # access list items from the beginning to the end
print(list[-1])                              # access the last item in the list
print(list[0:2])                              # access list items from the beginning to the second item 

list1 = ['grape', 'melon']
list2 = [0,1,2,3,4]

list3 = list1 + list2                        # concatenate two lists
print(list3) 

