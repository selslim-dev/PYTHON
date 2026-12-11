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