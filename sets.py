# A set of objects 

isSet = {} # an empty curly braces is a directory and you can't turn it into a set just by adding an object

set1 = {"object1", "object2", "object2"}

print(set1)

# Set Operations

set1.add("object3")

print(set1)

set1.remove("object1")

print(set1)

print("object1" in set1)

# Set Logic Operations

set2 = {"carol", "joao", "lucas", "jorge"}

set3 = {"sara", "carol", "giovana"}

intersection = set2 & set3
print(intersection) # Output: {'carol'}

print(set2.difference(set3)) # Output: {'joao', 'jorge', 'lucas'}

(print(set2.union(set3)))  # Output: {'sara', 'joao', 'giovana', 'lucas', 'jorge', 'carol'}

# superset = contains all the elements of another set
# subset = is fully contained on another set

setSub = {"candy","cotton", "lollipop"}

setSuper = {"candy","cotton", "lollipop", "chicken", "rice", "beans"}

print(setSub.issubset(setSuper)) # Output: true
print(setSuper.issubset(setSub)) # Output: false
print(setSuper.issuperset(setSub)) # Output: true