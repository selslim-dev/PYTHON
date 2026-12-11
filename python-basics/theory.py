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
# name_and_age = name + age # TypeError: can only concatenate str (not "int") to str

name = 'John Doe'
age = 26
name_and_age = name + str(age)
print(name_and_age) # John Doe26
name = 'John Doe'
age = 26
name_and_age = name  # Start with the name
name_and_age += str(age)  # Append the age as string
print(name_and_age)  # John Doe26

name = 'John Doe'
age = 26
name_and_age = f'My name is {name} and I am {age} years old'
print(name_and_age) # My name is John Doe and I am 26 years old
num1 = 5
num2 = 10
print(f'The sum of {num1} and {num2} is {num1 + num2}') # The sum of 5 and 10 is 15

my_str = "Hello world"
print(my_str[0])  # H
print(my_str[6])  # w
print(my_str[-1]) # d
print(my_str[1:4]) # ell
print(my_str[:7])  # Hello w
print(my_str[8:])  # rld
print(my_str)  # Hello world
print(my_str[:])  # Hello world
print(my_str[0:11:2])  # Hlowrd
print(my_str[::-1]) # dlrow olleH

uppercase_my_str = my_str.upper()
print(uppercase_my_str)  # HELLO WORLD
lowercase_my_str = my_str.lower()
print(lowercase_my_str)  # hello world
my_str = '  hello world  '
trimmed_my_str = my_str.strip()
print(trimmed_my_str)  # hello world
replaced_my_str = my_str.replace('hello', 'hi')
print(replaced_my_str)  # hi world
split_words = my_str.split()
print(split_words)  # ['hello', 'world']
my_list = ['hello', 'world']
joined_my_str = ' '.join(my_list)
print(joined_my_str)  # hello world
starts_with_hello = my_str.startswith('hello')
print(starts_with_hello)  # True
ends_with_world = my_str.endswith('world')
print(ends_with_world)  # True
world_index = my_str.find('world')
print(world_index)  # 6
o_count = my_str.count('o')
print(o_count)  # 2
capitalized_my_str = my_str.capitalize()
print(capitalized_my_str)  # Hello world
is_all_upper = my_str.isupper()
print(is_all_upper)  # False
is_all_lower = my_str.islower()
print(is_all_lower)  # True || #false otherwise
title_case_my_str = my_str.title()
print(title_case_my_str)  # Hello World


#### ================================= ####
## Conditional Statements and Comparison Operators  ##
#### ================================= ####

print(3 > 4) # False
print(3 < 4) # True
print(3 == 4) # False
print(4 == 4) # True
print(3 != 4) # True
print(3 >= 4) # False
print(3 <= 4) # True

age = 18
if age >= 18:
    print('You are an adult') # You are an adult

age = 12
if age >= 18:
    print('You are an adult')
else:
    print('You are not an adult yet') # You are not an adult yet

if age >= 18:
    print('You are an adult')
elif age >= 13:
    print('You are a teenager')
else:
    print('You are a child') # You are a child

age = 2
if age >= 65:
    print('You are a senior citizen')
elif age >= 30:
    print('You are an adult in your prime')
elif age >= 18:
    print('You are a young adult')
elif age >= 13:
    print('You are a teenager')
elif age >= 3:
    print('You are a young child')
else:
    print('You are a toddler or an infant') # You are a toddler or an infant

is_citizen = True
age = 25
if is_citizen:
    if age >= 18:
        print('You are eligible to vote') # You are eligible to vote
    else:
        print('You are not eligible to vote')
else:
    print('You are not eligible to vote')

print(bool(False)) # False
print(bool(0))  # False
print(bool('')) # False
print(bool(True)) # True
print(bool(1)) # True
print(bool('Hello')) # True

is_citizen = True
age = 25
print(is_citizen and age) # 25

response = False
print(response is False)
print(response is not None)