import math

x = float(input('value 1: '))
y = float(input('value 2: '))
z = float(input('value 3: '))

valOne = x ** z
valTwo = x ** y ** z
valThree = abs(x - y)
valFour = math.sqrt(valOne)

print(f"{valOne:.2f} {valTwo:.2f} {valThree:.2f} {valFour:.2f}")