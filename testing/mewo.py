x = float(input('How many feet walked? '))

def feet_to_steps(feet):
    steps = feet / 2.5
    return int(steps)

print(feet_to_steps(x))