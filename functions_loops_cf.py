'''
scores = 100

if scores <= 100 and scores >= 70:
    print('A')
elif scores < 70 and scores >= 60:
    print('B')
elif scores < 60 and scores >= 50:
    print('C')
elif scores < 50 and scores >= 40:
    print('D')
elif scores < 40 and scores >= 30:
    print('E')
elif scores < 30 and scores >= 0:
    print('F')
else:
    print('go home')
'''

'''
def numbers(x, y):
    return x + y
result = numbers(100, 50)
print(result)
'''

'''
def greet(name):
    print('hello', name)
greet('victor')
'''

'''
fruits = ['apple', 'banana', 'orange', 'mango', 'pineapple', 'watermelon', 'pawpaw', 'grapes', 'strawberry', 'cherry', 'pear', 'peach', 'guava', 'coconut', 'lemon']
for x in fruits:
    print(x)
'''

'''
numbers = [2, 3, 4, 5, 6, 7, 8, 9]

for x in numbers:
    if x % 2 == 0:
        print(x, 'is even')
    else:
        print(x, 'is odd')    
'''

'''
number1 = int(input('enter the number: '))
operator = input('enter operator(+, -, *, /): ')
number2 = int(input('enter the number: '))

if operator == '+':
    print('result:', number1 + number2)
elif operator == "-":
    print('result:', number1 - number2)
elif operator == "*":
    print('result:', number1 * number2)
elif operator == '/':
    if number2 == 0:
        print('error')
    else:
        print('result:', number1 / number2)
else:
    print('invalid operator') 
'''        

'''
def calculator(num1=0, num2=0):
    num1 = int(input('enter the number: '))
    operator = input('enter operator(+, -, *, /): ')
    num2 = int(input('enter the number: '))

    if operator == '+':
        print('result:', num1 + num2)
    elif operator == "-":
        print('result:', num1 - num2)
    elif operator == "*":
        print('result:', num1 * num2)
    elif operator == '/':
        if num2 == 0:
            print('error')
        else:
            print('result:', num1 / num2)
    else:
        print('invalid operator') 

calculator()
'''

def greet(name):
    print('good morning', name)
# greet('victor')    
