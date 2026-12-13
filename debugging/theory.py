def add(a, b):
    result = a + b
    print(f'Adding {a} and {b} gives {result}')
    return result

add(5, 6)

# import pdb
# def divide(a, b):
#     pdb.set_trace()
#     return a / b

# print(divide(10, 2))


try:
    x = 10 / 0
except ZeroDivisionError:
    print("You can't divide by zero!")

    x = 10 / 2
except ZeroDivisionError:
    print("You can't divide by zero!")
else:
    print('Division successful:', x)
finally:
    print('This block always runs.')