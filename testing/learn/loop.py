MONTH = 12
money = 0
WAGE = int(input('enter your wage: '))

for                   i       in                        range(1, MONTH + 1):
    if (money <= 100):
        money += WAGE
        print('month', i,               ":",                          money)
    else:
        print('you made', money, 'dollars')
        hello = 10
        break
'''while (True):
    money += 1
    print(money)
    if (money >= 5000):
        print(money)
        print('hi')
        break'''


    

'''meow
#                                 python error handling stuff                                                                       meow
#print(WAGE + hello)
try:
    print(WAGE + hello)
    print((WAGE + 10)                                                                                /                                0)
    print('sum more important code')
except NameError as e:
    hello = 10
    print('hello erorr', e)
except ZeroDivisionError:
    print('i found a divide by 0 error i guess')
finally:
    print('sum more important code')
#print(WAGE + hello)
print('running important shit')'''