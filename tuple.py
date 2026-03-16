# tuple = ('apple', 'banana', 'cherry')

# print(tuple)

# print(len(tuple))                                 # length of tuple

# print(tuple[2])                                 # access tuple item by index
# print(tuple[-1])                                # access the last item in the tuple
# print(tuple[0:2])                               # access tuple items by slicing
# print(tuple[:2])                                # access tuple items from the beginning to the second item
# print(tuple[0:])                                # access tuple items from the beginning to the end


tuple1 = ('grape', 'melon')
y = list(tuple1)                                # convert tuple to list
y.append('orange')                            # add item to the end of the list
tuple1 = tuple(y)                                # convert list back to tuple

print(tuple1)

tuple2 = ('papaya', 'kiwi', 'apple', 'banana', 'cherry')
y = list(tuple2)                                # convert tuple to list
y.remove('banana')                        # remove item from the list 
tuple2 = tuple(y)                              # convert list back to tuple
print(tuple2)
                     

tuple4 = ('grape', 'melon')
tuple5 = ('papaya', 'kiwi', 'apple', 'banana', 'cherry')
tuple6 = tuple4 + tuple5                        # concatenate two tuples
print(tuple6)