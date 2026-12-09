import random

ROUNDS = 3

def main():

    rounds_left = ROUNDS - 1
    user_point = 0
    bot_point = 0
    while (rounds_left >= 0):
        bot_input = ['Rock', 'Paper', 'Scissors']
        bot_choice = random.choice(bot_input)
        print('---------------Game---------------')
        user_input = input('Rock, Paper, or Scissors: ').title()
        if (user_input != 'Rock' and user_input != 'Paper' and user_input != 'Scissors'):
            print("That's not valid, try again", "The valid inputs are: Rock, Paper, Scissors")
        else:
            print('Rounds remaining:', rounds_left)
            print('The user picked:', user_input)
            print('The bot picked:', bot_choice)

            options = user_input + bot_choice
    
            if (options == 'PaperScissors' or options == 'ScissorsRock' or options == 'RockPaper'):
            
                print("That's a loss for this round!")
                bot_point += 1
                rounds_left -= 1
    
            elif (user_input == bot_choice):
            
                print('A draw!')
                rounds_left -= 1
    
            else:
            
                print("You win this round!")
                user_point += 1
                rounds_left -= 1
    print('--------------Who won?----------------')
    if (bot_point > user_point):
        print('u r loser')
        print(bot_point, 'to', user_point)

    elif (bot_point < user_point):
        print('Ur weiner!!!!!!')
        print(bot_point, 'to', user_point)
    else:
        print("no one wins")
        print(bot_point, 'to', user_point)
            
main()