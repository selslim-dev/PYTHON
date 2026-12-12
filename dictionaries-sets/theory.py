pizza = {
    'name': 'Margherita Pizza',
    'price': 8.9,
    'calories_per_slice': 250,
    'toppings': ['mozzarella', 'basil']
}
pizza = dict([('name', 'Margherita Pizza'), ('price', 8.9), ('calories_per_slice', 250), ('toppings', ['mozzarella', 'basil'])])
print(pizza['name']) # 'Margherita Pizza'

############### METHODS #################
# get(key, value)
pizza.get('toppings', []) # ['mozzarella', 'basil']

# keys()
pizza.keys()
# dict_keys(['name', 'price', 'calories_per_slice', 'toppings'])

# values()
pizza.values()
# dict_values(['Margherita', 8.9, 250, ['mozzarella', 'basil']])

pizza.items()
# dict_items([('name', 'Margherita'), ('price', 8.9), ('calories_per_slice', 250), ('toppings', ['mozzarella', 'basil'])])

pizza.clear()


## looping
products = {
    'Laptop': 990,
    'Smartphone': 600,
    'Tablet': 250,
    'Headphones': 70,
}
# over values
for price in products.values():
    print(price)

# over keys
for product in products.keys():
    print(product)
for product in products:
    print(product)

## over key value pairs
for product in products.items():
    print(product)

for product, price in products.items():
    print(product, price)


products = {
    'Laptop': 990,
    'Smartphone': 600,
    'Tablet': 250,
    'Headphones': 70,
}
for product, price in products.items():
    products[product] = round(price * 0.8)
print(products)

for product in enumerate(products):
    print(product)
for index, product in enumerate(products):
    print(index, product)

for index, price in enumerate(products.values()):
    print(index, price)

for index, product in enumerate(products.items()):
    print(index, product)

for index, product in enumerate(products.items(), 1):
    print(index, product)

########################======########################
######################## sets ########################
########################======########################
my_set = {1,2,3,4,5}
set() # Set
{}    # Dictionary

## methods
my_set.add(6)
my_set.add(5) ## will not change because 5 is already in

my_set.remove(4)
my_set.discard(4)

my_set.clear()

my_set = {1, 2, 3, 4, 5}
your_set = {2, 3, 4, 6}
print(your_set.issubset(my_set)) # False
print(my_set.issuperset(your_set)) # False

print(my_set.isdisjoint(your_set)) # False

my_set | your_set # {1, 2, 3, 4, 5, 6}
my_set & your_set # {2, 3, 4}
my_set - your_set # {1, 5}
my_set ^ your_set # {1, 5, 6}


########################======########################
###################### modules #######################
########################======########################
import math as m
from math import radians, sin, cos

angle_degrees = 40
angle_radians = radians(angle_degrees)

sine_value = sin(angle_radians)
cos_value = cos(angle_radians)

print(sine_value) # 0.6427876096865393
print(cos_value)  # 0.766044443118978

import datetime
birthday = datetime.date(1959, 7, 15)
print(birthday.day)    # 15
print(birthday.month)  # 7
print(birthday.year)   # 1959