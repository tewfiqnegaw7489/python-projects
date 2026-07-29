# import random
# max_guessses = 10
# num_digits = 3 
# def main():
#     while True:
#         secretnum = getsecretnum()
#         print("i have thought of a number")
#         print("you have {} guesses to get it.".format(max_guessses))
        
#         numguesses = 1
        
#         while numguesses <= max_guessses:
#             guess = ''
#             while len(guess) != num_digits or not guess.isdecimal():
#                 print("guess#{}:".format(numguesses))
#                 guess = input(">")

#             clues = getclues(guess, secretnum)
#             print(clues)
#             numguesses += 1
#         if guess == secretnum:
#             break

#         if numguesses > max_guessses:
#             print("you ran out of guesses")
#             print("the number is {}".format(secretnum))
#         print('do you wanna play again? (yes/no)')
#         if not input("> ").lower().startswith("y"):
#             break
#     print('thanks for playing')
# def getclues(guess, secretnum):
#     if guess == secretnum:
#         return 'you got it!!!!! '
    

#     clues = []
#     for i in range(len(guess)):
#         if guess[i] == secretnum[i]:
#             clues.append("fermi")
#         elif guess[i] in secretnum:
#             clues.append("pico")
#     if len(clues) == 0:
#         return 'begals'
#     else:
#         clues.sort()
#         return' '.join(clues)



# def getsecretnum():       
#     numbers = list('0123456789')
#     random.shuffle(numbers)
#     secretnum= ''
#     for i in range(num_digits):
#         secretnum += numbers[i]

#     return secretnum
# if __name__ == "__main__":
#     main()



# print('Here are', numbdays, 'birthdays:')
# birthdays = getbirthdays(numbdays)
# for i, birthday in enumerate(birthdays):
#     if i != 0:
#         print(',',end='')
#     monthname = MONTHS[birthday.month - 1]
#     dateText = '{} {}'.format(monthname, birthday.day)
#     print(dateText, end='')
# print()
# print()
# match = getmatch(birthdays)

# if match != None:
#     monthName = MONTHS[match.month - 1]
#     dateText = '{} {}'.format(monthName, match.day)
#     print('multiple people have a birthday on', dateText)
# else:
#     print('there are no matching birthdays.')
#     print()

#   # Run through 100,000 simulations:
# print('Generating', numbdays, 'random birthdays 100,000 times...')
# input('Press Enter to begin...')

# print('Let\'s run another 100,000 simulations.')
# simMatch = 0 # How many simulations had matching birthdays in them.
# for i in range(100_000):
#   # Report on the progress every 10,000 simulations:
#     if i % 10_000 == 0:
#         print(i, 'simulations run...')
#     birthdays = getbirthdays(numbdays)
#     if getmatch(birthdays) != None:
#         simMatch = simMatch + 1
# print('100,000 simulations run.')

#  # Display simulation results:
# probability = round(simMatch / 100_000 * 100, 2)
# print('Out of 100,000 simulations of', numbdays, 'people, there was a')
# print('matching birthday in that group', simMatch, 'times. This means')
# print('that', numbdays, 'people have a', probability, '% chance of')
# print('having a matching birthday in their group.')
# print('That\'s probably more than you would think!')


import sys
import random
import time
import bext

width, height = bext.size()
width -= 1
number_of_logos = 1
pause_amount = 0.1
UP_RIGHT = 'ur'
UP_LEFT = 'ul'
DOWN_RIGHT= 'dr'
DOWN_LEFT = 'dl'
directions = (UP_RIGHT, UP_LEFT, DOWN_RIGHT, DOWN_LEFT)
colors =  ['red', 'green', 'yellow', 'blue', 'magenta', 'cyan', 'white']
COLOR = 'color'
X = 'x'
Y = 'y'
DIR = "direction"
def main():
    bext.clear()
    logos = []
    for i in range(number_of_logos):
        logos.append({COLOR: random.choice(colors),
                      X: random.randint(1, width - 3),
                      Y: random.randint(1, height - 1),
                      DIR: random.choice(directions)})
        if logos[-1][X] % 2 == 1:
            logos[-1][X] -= 1
    cornerbounces = 0
    while True:
        for logo in logos:
            bext.goto(logo[X], logo[Y])
            print('   ', end='')
            originaldirection = logo[DIR]
        
            if logo[X] == 0 and logo[Y] == 0:
                logo[DIR] = DOWN_RIGHT
                cornerbounces += 1
            elif logo[X] == width - 3 and logo[Y] == 0:
                logo[DIR] = DOWN_LEFT
                cornerbounces += 1
            elif logo[X] == width - 3 and logo[Y] == height - 1:
                logo[DIR] = UP_LEFT
                cornerbounces += 1
            elif logo[X] == 0 and logo[Y] == height - 1:
                logo[DIR] = UP_RIGHT
                cornerbounces += 1
            elif logo[X] == 0 and logo[DIR] == UP_LEFT:
                logo[DIR] = UP_RIGHT
            elif logo[X] == 0 and logo[DIR] == DOWN_LEFT:
                logo[DIR] = DOWN_RIGHT
            elif logo[X] == width - 3 and logo[DIR] == UP_RIGHT:
                logo[DIR] = UP_LEFT
            elif logo[X] == width - 3 and logo[DIR] == DOWN_RIGHT:
                logo[DIR] = DOWN_LEFT
            elif logo[Y] ==  0 and logo[DIR] == UP_RIGHT:
                logo[DIR] = DOWN_RIGHT
            elif logo[Y] == 0 and logo[DIR] == UP_LEFT:
                logo[DIR] = DOWN_LEFT  
            elif logo[Y] == height - 1 and logo[DIR] == DOWN_RIGHT:
                logo[DIR] = UP_RIGHT
            elif logo[Y] == height -1 and logo[DIR] == DOWN_LEFT:
                logo[DIR] = UP_LEFT
            if  logo[DIR] != originaldirection:
                logo[COLOR] = random.choice(colors)
            if logo[DIR] == UP_RIGHT:
                logo[X] += 2
                logo[Y] -= 1
            elif logo[DIR] == UP_LEFT:       
                logo[X] -= 2
                logo[Y] -= 1
            elif logo[DIR] == DOWN_RIGHT:
                logo[X] += 2
                logo[Y] += 1
            elif logo[DIR] == DOWN_LEFT:
                logo[X] -= 2
                logo[Y] += 1

        bext.goto(5, 8)
        bext.fg('white')
        print('cornerbounces:', cornerbounces, end='')

        for logo in logos:
            bext.goto(logo[X], logo[Y])
            bext.fg(logo[COLOR])
            print('DVD', end='')
        bext.goto(0, 0)
        sys.stdout.flush()
        time.sleep(pause_amount)
if __name__ == '__main__':
    main()            



            


                       





