x = int(input('Number: '))
y = int(input('Divide: '))
type = input('Type of calculation: ')
hello = 1

def division(x, y):
    z = x // y
    # z is local in this func
    return z

def allTools(x, y, type):

    print('checking')
    if (type == 'multiplication'):
        z = x * y
        return z
    
    print('checking')
    if (type == 'division'):
        z = division(x, y)
        return z
    
    print('checking')
    if (type == 'subtraction'):
        z = x - y
        return z
    
    print('checking')
    if (type == 'addition'):
        z = x + y
        return z
    else:
        print('invalid operator')

a = division(x, y)
b = division(a, y)
c = division(b, y)
d = allTools(b, a, type)

print(x, a, b, c)

print(b, a, d)

print('----------math-----------')
print('type of calculation:', type)
print(allTools(x, y, type))