import random

MAX = 1000
MIN = 1
ATTEMPT = 9
guessing_number = random.randint(MIN, MAX)

def main():
    remaining = ATTEMPT
    guessed_number = int(input('Guess a number from 1-1000: '))
    while(True):
        if (guessed_number == guessing_number):
            print("youv'e diden it")
            break
        elif (guessing_number != guessed_number):
            if (remaining == 0):
                print('u los')
                print('the number was', guessing_number)
                break
            if (guessing_number <= guessed_number):
                print("The number is: Lower")
            elif (guessing_number >= guessed_number):
                print("The number is: Higher")
            remaining = remaining - 1
            print("you have", remaining + 1, "remaining attempt(s)")
            guessed_number = int(input("try agian: "))

main()