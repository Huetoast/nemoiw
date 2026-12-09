miles_per_gallon = float(input('Miles per gallon: '))
dollars_per_gallon = float(input('Dollars per gallon: '))

def driving_cost(miles_per_gallon, dollars_per_gallon, miles_driven):
    cost = miles_driven / miles_per_gallon * dollars_per_gallon
    return cost

print(f"{driving_cost(miles_per_gallon, dollars_per_gallon, 10):.2f}")
print(f"{driving_cost(miles_per_gallon, dollars_per_gallon, 50):.2f}")
print(f"{driving_cost(miles_per_gallon, dollars_per_gallon, 400):.2f}")