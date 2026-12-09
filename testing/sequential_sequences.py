number = int(input('how many numbers do you want to add: '))

def adding_sequence(max):
    total = 0
    for number in range(1, max + 1):
        total = number + total
    return total

def fibonacci(max):
    total = 0
    total2 = 0
    storage = 1
    for number in range(2, max + 1):
        print(total, end=' ')
        total2 = total
        total = storage
        storage = total + total2
    return total

print('--------addition---------')
#print(adding_sequence(number))
print('--------fibonacci---------')
#print(fibonacci(number))

# vvvvvv neko shit vvvvvv

import time

def neko_function(n):
    return n * (n + 1) // 2

starTing = time.perf_counter()
result2 = neko_function(number)
endTing = time.perf_counter()

print(f"Result: {result2}")
print(f"Neko Runtime: {endTing - starTing:.10f} seconds\n")

starTing = time.perf_counter()
result1 = adding_sequence(number)
endTing = time.perf_counter()

print(f"Result: {result1}")
print(f"Mocha Runtime: {endTing - starTing:.10f} seconds\n")
