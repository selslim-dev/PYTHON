##=========================##
########### Lists ########### 
##=========================##
cities = ['Los Angeles', 'London', 'Tokyo']
cities[0] # 'Los Angeles'
cities = ['Los Angeles', 'London', 'Tokyo']
cities[-1] # 'Tokyo'

developer = 'Jessica'
list(developer) # ['J', 'e', 's', 's', 'i', 'c', 'a']
print(developer) # Jessica
print(developer[0]) #J

programming_languages = ['Python', 'Java', 'C++', 'Rust']
programming_languages[0] = 'JavaScript'
print(programming_languages) # ['JavaScript', 'Java', 'C++', 'Rust']
developer = ['Jane Doe', 23, 'Python Developer']
del developer[1]
print(developer) # ['Jane Doe', 'Python Developer']

'Rust' in programming_languages # True
'JavaScript' in programming_languages # False

## Nested Lists
developer = ['Alice', 25, ['Python', 'Rust', 'C++']]
developer[2] # ['Python', 'Rust', 'C++']
developer[2][1] # 'Rust'

developer = ['Alice', 34, 'Rust Developer']
name, age, job = developer
print(name) # 'Alice'
print(age) # 34
print(job) # 'Rust Developer'
name, *rest = developer
print(name) # 'Alice'
print(rest) # [34, 'Rust Developer']

## slicing
desserts = ['Cake', 'Cookies', 'Ice Cream', 'Pie', 'Brownies']
desserts[1:4] # ['Cookies', 'Ice Cream', 'Pie']

numbers = [1, 2, 3, 4, 5, 6]
numbers[1::2] # [2, 4, 6]

######### Methods Used for Lists ############
# append(value) -- add an item at the end of a list 
numbers = [1, 2, 3, 4, 5]
numbers.append(6)
print(numbers) # [1, 2, 3, 4, 5, 6]

even_numbers = [6, 8, 10]
numbers.append(even_numbers)
print(numbers) # [1, 2, 3, 4, 5, [6, 8, 10]]

# extend(val) -- works like append but adds all the elements of a list one by one 
numbers = [1, 2, 3, 4, 5]
even_numbers = [6, 8, 10]
numbers.extend(even_numbers)
print(numbers) # [1, 2, 3, 4, 5, 6, 8, 10]

# insert(index, value) -- insert value at index in a list
numbers = [1, 2, 3, 4, 5]
numbers.insert(2, 2.5)
print(numbers) # [1, 2, 2.5, 3, 4, 5]

# remove(value) -- removes value from list (first occurence)
numbers = [10, 20, 30, 40, 50, 50]
numbers.remove(50)
print(numbers) # [10, 20, 30, 40, 50]

# pop(index) -- renoves value at index (if no index is specified the last el is removed)
numbers = [1, 2, 3, 4, 5]
numbers.pop(1) # The number 2 is returned
numbers = [1, 2, 3, 4, 5]
numbers.pop() # The number 5 is returned

# clear() -- empty a list
numbers = [1, 2, 3, 4, 5]
numbers.clear()
print(numbers) # []

# sort() -- sort the elements in place
numbers = [19, 2, 35, 1, 67, 41]
numbers.sort()
print(numbers) # [1, 2, 19, 35, 41, 67]

# sorted() -- this one is  function that worls the same way as sort()
numbers = [19, 2, 35, 1, 67, 41]
sorted_numbers = sorted(numbers)
print(numbers) # [19, 2, 35, 1, 67, 41]
print(sorted_numbers) # [1, 2, 19, 35, 41, 67]

# reverse() -- reverses a list
numbers = [6, 5, 4, 3, 2, 1]
numbers.reverse()
print(numbers) # [1, 2, 3, 4, 5, 6]

# index(element) -- returns the index of the element
programming_languages = ['Rust', 'Java', 'Python', 'C++']
programming_languages.index('Java') # 1


############### Tuples ##################
# A tuple is a Python data type used to create an ordered sequence of values. Tuples can contain a mixed set of data types :
# they look a lot like Lists
developer = ('Alice', 34, 'Rust Developer')
developer = 'Alice', 34, 'Rust Developer'
print(developer) # ('Alice', 34, 'Rust Developer')


##=========================##
########### LOOPS ########### 
##=========================##
programming_languages = ['Rust', 'Java', 'Python', 'C++']
for language in programming_languages:
    print(language)

for char in 'code':
    print(char)

categories = ['Fruit', 'Vegetable']
foods = ['Apple', 'Carrot', 'Banana']
for category in categories:
    for food in foods:
        print(category, food)

secret_number = 3
guess = 0

while guess != secret_number:
    guess = int(input('Guess the number (1-5): '))
    if guess != secret_number:
        print('Wrong! Try again.')
print('You got it!')

developer_names = ['Jess', 'Naomi', 'Tom']
for developer in developer_names:
    if developer == 'Naomi':
        break
    print(developer)

for developer in developer_names:
    if developer == 'Naomi':
        continue
    print(developer)

words = ['sky', 'apple', 'rhythm', 'fly', 'orange']
for word in words:
    for letter in word:
        if letter.lower() in 'aeiou':
            print(f"'{word}' contains the vowel '{letter}'")
            break
    else:
        print(f"'{word}' has no vowels")

# range(start, stop, step) function used to generate a sequence of integers
for num in range(3):
    print(num)

for num in range(1, 5):
    print(num)

for num in range(2, 11, 2):
    print(num)

languages = ['Spanish', 'English', 'Russian', 'Chinese']
index = 0
for language in languages:
    print(f'Index {index} and language {language}')
    index += 1


languages = ['Spanish', 'English', 'Russian', 'Chinese']
# enumerate() function -- used instead of incrementing the index for each loop iteration
list(enumerate(languages))

for index, language in enumerate(languages):
    print(f'Index {index} and language {language}')

developers = ['Naomi', 'Dario', 'Jessica', 'Tom']
ids = [1, 2, 3, 4]

for name, dev_id in zip(developers, ids):
    print(f'Name: {name}')
    print(f'ID: {dev_id}')

even_numbers = []
for num in range(21):
    if num % 2 == 0:
        even_numbers.append(num)
print(even_numbers)

even_numbers = [num for num in range(21) if num % 2 == 0]
print(even_numbers)

numbers = [1, 2, 3, 4, 5]
result = [(num, 'Even') if num % 2 == 0 else (num, 'Odd') for num in numbers]
print(result)

words = ['tree', 'sky', 'mountain', 'river', 'cloud', 'sun']
def is_long_word(word):
    return len(word) > 4
long_words = list(filter(is_long_word, words))
print(long_words) # ['mountain', 'river', 'cloud']

celsius = [0, 10, 20, 30, 40]
def to_fahrenheit(temp):
    return (temp * 9/5) + 32
fahrenheit = list(map(to_fahrenheit, celsius))
print(fahrenheit) # [32.0, 50.0, 68.0, 86.0, 104.0]

numbers = [1, 2, 3, 4, 5]
def square(num):
    return num ** 2
squared_numbers = list(map(square, numbers))
print(squared_numbers) # [1, 4, 9, 16, 25]

result = (lambda x: (x**2 + 2*x - 1) if x > 0 else (x**3 - x + 4))(3)
print(result)  # 14