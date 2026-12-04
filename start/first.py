#### ================================= ####
## understanding variables and data types ##
#### ================================= ####
print('Hello world!') # Hello world!
print('My favorite colors are', 'blue', 'green', 'red') # Output: My favorite colors are blue green red

name = 'John Doe' # Python knows this is a string
age = 25 # Python knows this is an integer
age = 25
age = 'Twenty-five' #now contains a string instead of an integer 

my_integer_var = 10
print('Integer:', my_integer_var) # Integer: 10
my_float_var = 4.50
print('Float:', my_float_var) # Float: 4.5
my_string_var = 'hello'
print('String:', my_string_var) # String: hello
my_boolean_var = True
print('Boolean:', my_boolean_var) # Boolean: True

developer = 'Devin'
print(type(developer)) # <class 'str'>
my_integer_var = 10
print(type(my_integer_var))  # <class 'int'>
my_float_var = 4.50
print(type(my_float_var))  # <class 'float'>
my_string_var = 'hello'
print(type(my_string_var))  # <class 'str'>
my_boolean_var = True
print(type(my_boolean_var))  # <class 'bool'>

account_balance = '12'
isinstance(account_balance, int) # False
account_balance = 12
isinstance(account_balance, (int, float)) # True