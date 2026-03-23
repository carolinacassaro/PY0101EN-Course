# a list with str for index (keys)

dictionarie = {}

dictionarie["key1"]= "adding a value"
print(dictionarie)

print(dictionarie.values())
print(dictionarie.keys())


del(dictionarie["key1"])
print(dictionarie)

"""
Scenario:Inventory Store
The inventory store scenario project utilizes a dictionary-based approach to develop a robust system for managing and tracking inventory in a retail store.
Note:- You will be working with two product details.

Task-1 Create an empty dictionary
First you need to create an empty dictionary, where you will be storing the product details.
"""

inventory = {}

"""
Task-2 Store the first product details in variable

Product Name= Mobile phone
Product Quantity= 5
Product price= 20000
Product Release Year= 2020
"""

ProductNo1 = "Mobile Phone"
ProductNo1_quantity = 5
ProductNo1_price = 20000
ProductNo1_releaseYear= 2020

# Task-3 Add the details in inventory
inventory["ProductNo1"]= ProductNo1
inventory["ProductNo1_quantity"]= ProductNo1_quantity
inventory["ProductNo1_price"]= ProductNo1_price
inventory["ProductNo1_releaseYear"]=ProductNo1_releaseYear

"""
Task-4 Store the second product details in a variable.

Product Name= "Laptop"
* Product Quantity= 10
* Product price = 50000
* Product Release Year= 2023
"""

ProductNo2 = "Laptop"
ProductNo2_quantity = 10
ProductNo2_price = 50000
ProductNo2_releaseYear= 2023

# Task-5 Add the item detail into the inventory.

inventory["ProductNo2"]= ProductNo2
inventory["ProductNo2_quantity"]= ProductNo2_quantity
inventory["ProductNo2_price"]= ProductNo2_price
inventory["ProductNo2_releaseYear"]=ProductNo2_releaseYear

# Task-6 Display the Products present in the inventory

print(inventory)

# Task-7 Check if `ProductNo1_releaseYear` and `ProductNo2_releaseYear` is in the inventory

print("ProductNo1_releaseYear" in inventory)
print("ProductNo2_releaseYear" in inventory)

# Task-8 Delete release year of both the products from the inventory

if ("ProductNo1_releaseYear" in inventory):
    del(inventory["ProductNo1_releaseYear"])

if ("ProductNo2_releaseYear" in inventory):
    del(inventory["ProductNo2_releaseYear"])

print(inventory)


test = {"key1": 1, "ke2": "2", "key3": (3, "tuple")}

# How to transform into a list

print(list(test.keys()))
print(list(test.values()))
