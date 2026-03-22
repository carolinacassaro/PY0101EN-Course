# Lists are mutable and can have only one element


# Adding elements to the list
# remember to add [], only append method accepts one parameter, being it of any type

list = [1, 2, 3]

list.extend([4, 5, 6]) # adds 3 new elements
list += ["concatenating", 3, "elements"] # this also adds 3 elements = concatenates

list += "oi" # When add/extending strings, each word becomes an element
list += ["oi"] # But using square bracets adds the whole string

list.append("oi") # In this case it also adds only one element as a string

list.append([7, 8, 9]) # adds only one element (nested)
list.append(("Adds", "a tuple"))
list.append(8)


print(list)

print(list[6]) # Output: [7,8,9]

# Changing list elements

list1 = ["before changing", 2]

print(list1) # Output: 'before changing', 2

list1[0] = "After changing"

print(list1) # Output: 'After changing', 2

# Deleting list elements

del(list1[1])

print(list1) # Output: 'After changing'

# Turning strings into lists

str = "Rock band"

strToList = str.split()

print(strToList)

# Cloning a list - we use clone when we don't want both variables refering to the same list in memory

B = ["banana", "this will change, but not in A"]

A = B[:] # "Slices" the list from the start to the end of it, getting the whole list and cloning it

print(A)

B[1] = "told you"

print(B)
print(A)

