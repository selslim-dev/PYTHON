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