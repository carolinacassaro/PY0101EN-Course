
# creating a tuple: more than 1 item, comma division, ()
# OBS.: they are IMMUTABLE 

tuple1 = ("item1", 2, 3.0, [1, 2, 3], (4, 5, 6))

# accessing elements

print(tuple1[0])  # Output: item1
print(tuple1[3])  # Output: [1, 2, 3]

print(tuple1[-len(tuple1)]) # Output: first element
print(tuple1[-1]) # Output: last element

# getting the type of variables

print(type(tuple1)) # Output:tuple
print(type(tuple1[3])) # Output:list

# getting tuple size

print(len(tuple1))

# concatenating tuples

tuple2 = tuple1 + ("tuple2 start", "last item") # one can only concatenate two tuples, no other type

# slicing tuples

print(tuple1[0:2]) # Output: first nand second element (exclusive = it doesn't include the last index)

# sorting tuples (condition: elements must be the same type (int and float works))

intTuple = (2,4,1,5,0,3, 6.0)
ratingSortedObject = sorted(intTuple)

print(intTuple)
print(ratingSortedObject)

strTuple = ("b", "e", "A", "d", "c", "a", "x", "1") #Numbers, uppercases, lowercases
sortedTuple = sorted(strTuple)

print(strTuple)
print(sortedTuple)

# Nesting tuples

nestedTuple = ("example", ("example2", 2), ("example3", (3,"third nest")))
print(nestedTuple[1][0]) # Output: example2
print(nestedTuple[2][1][1]) # Output: third nest

# Fiding the first index of a certain variable

tupleTest = (1, "love", "voleyball")

print(tupleTest.index(1)) # Output: 0
print(tupleTest.index("love")) # Output: 1
print(tupleTest.index(5)) # Output: error - you can't try to find an element that is not in the tuple