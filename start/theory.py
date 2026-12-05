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


#### ================================= ####
## understanding strings ##
#### ================================= ####
print('Hello\nworld')
# Hello
# world
print('Name:\tAlice')  # Name:   Alice
print('C:\\Users\\Alice')  # C:\Users\Alice

my_str = 'Hello world'
print('Hello' in my_str)  # True
print('hey' in my_str)    # False
print('hi' in my_str)    # False
print('e' in my_str)  # True
print('f' in my_str)  # False

my_str = 'Hello world'
print(len(my_str)) #11

my_str = "Hello world"
print(my_str[0])  # H
print(my_str[6]) #w (there is a space between hello and world so [5] is blank)
my_str = 'Hello world'
print(my_str[-1])  # d (starts from the last and retreats as we descrease the num)
print(my_str[-2]) # l

greeting = 'hi'
greeting = 'hello' #values are immutable
print(greeting) # hello
## But :
greeting = 'hi'
# greeting[0] = 'H' # TypeError: 'str' object does not support item assignment

my_str_1 = 'Hello'
my_str_2 = "World"
str_plus_str = my_str_1 + ' ' + my_str_2
print(str_plus_str) # Hello World

sound = 'ha'
repeated_sound = sound * 3
print(repeated_sound) # hahaha

name = 'John Doe'
age = 26
name_and_age = name + age # TypeError: can only concatenate str (not "int") to str