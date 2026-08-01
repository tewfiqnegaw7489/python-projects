import random
max_guessses = 10
num_digits = 3 
def main():
    while True:
        secretnum = getsecretnum()
        print("i have thought of a number")
        print("you have {} guesses to get it.".format(max_guessses))
        
        numguesses = 1
        
        while numguesses <= max_guessses:
            guess = ''
            while len(guess) != num_digits or not guess.isdecimal():
                print("guess#{}:".format(numguesses))
                guess = input(">")

            clues = getclues(guess, secretnum)
            print(clues)
            numguesses += 1
        if guess == secretnum:
            break

        if numguesses > max_guessses:
            print("you ran out of guesses")
            print("the number is {}".format(secretnum))
        print('do you wanna play again? (yes/no)')
        if not input("> ").lower().startswith("y"):
            break
    print('thanks for playing')
def getclues(guess, secretnum):
    if guess == secretnum:
        return 'you got it!!!!! '
    

    clues = []
    for i in range(len(guess)):
        if guess[i] == secretnum[i]:
            clues.append("fermi")
        elif guess[i] in secretnum:
            clues.append("pico")
    if len(clues) == 0:
        return 'begals'
    else:
        clues.sort()
        return' '.join(clues)



def getsecretnum():       
    numbers = list('0123456789')
    random.shuffle(numbers)
    secretnum= ''
    for i in range(num_digits):
        secretnum += numbers[i]

    return secretnum
if __name__ == "__main__":
    main()



print('Here are', numbdays, 'birthdays:')
birthdays = getbirthdays(numbdays)
for i, birthday in enumerate(birthdays):
    if i != 0:
        print(',',end='')
    monthname = MONTHS[birthday.month - 1]
    dateText = '{} {}'.format(monthname, birthday.day)
    print(dateText, end='')
print()
print()
match = getmatch(birthdays)

if match != None:
    monthName = MONTHS[match.month - 1]
    dateText = '{} {}'.format(monthName, match.day)
    print('multiple people have a birthday on', dateText)
else:
    print('there are no matching birthdays.')
    print()

  # Run through 100,000 simulations:
print('Generating', numbdays, 'random birthdays 100,000 times...')
input('Press Enter to begin...')

print('Let\'s run another 100,000 simulations.')
simMatch = 0 # How many simulations had matching birthdays in them.
for i in range(100_000):
  # Report on the progress every 10,000 simulations:
    if i % 10_000 == 0:
        print(i, 'simulations run...')
    birthdays = getbirthdays(numbdays)
    if getmatch(birthdays) != None:
        simMatch = simMatch + 1
print('100,000 simulations run.')

 # Display simulation results:
probability = round(simMatch / 100_000 * 100, 2)
print('Out of 100,000 simulations of', numbdays, 'people, there was a')
print('matching birthday in that group', simMatch, 'times. This means')
print('that', numbdays, 'people have a', probability, '% chance of')
print('having a matching birthday in their group.')
print('That\'s probably more than you would think!')
