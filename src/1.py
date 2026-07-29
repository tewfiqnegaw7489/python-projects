import random
num_digits = 3
max_numguesses = 10


def main():
    print('''Bagels, a deductive logic game.
By Al Sweigart al@inventwithpython.com
I am thinking of a {}-digit number with no repeated digits.
Try to guess what it is. Here are some clues:
When I say:pico
That means:One digit is correct but in the wrong position.
When I say:Fermi
That means: One digit is correct and in the right position.
When I say:Bagels
That means:No digit is correct.
For example, if the secret number was 248 and your guess was 843, the
clues would be Fermi Pico.'''.format(num_digits) )

    while True:
        secretnum = getsecretnum()
        print('i have thought  a number')
        print('you have {} guesses.'.format(max_numguesses))

        numguesses= 1

        while numguesses <= max_numguesses:        
            guess = ''
            while len(guess) != num_digits or not guess.isdecimal():
                print('guess#{}: '.format(numguesses)) 
                guess = input('> ')

            clues = getclues(guess, secretnum)
            print(clues)
            numguesses += 1

            if guess == secretnum:
                break
            if numguesses > max_numguesses:
                print("you ran out of guesses")
                print('the number was {}.format(seretnum)')
        print('do you wanna play again? (yes/no)')
        if not input('').lower().startswith('y'):
            break


def getsecretnum():
    numbers = list('0123456789')
    random.shuffle(numbers)
    secretnum = ''
    for i in range(num_digits):
        secretnum += str(numbers[i])
    return secretnum


def getclues(guess, secretnum):
    if guess == secretNum:
        return 'youh got it'
    # check if they r equal

    # loop throuhj guess
    # if guess[i] eq se[i]
    # if guess[i] is in sec
    clues = []
    for i in range(len(guess)):
        if guess[i] == secretnum[i]:
# A correct digit is in the correct place.
            clues.append('Fermi')
        elif guess[i] in secretnum:
# A correct digit is in the incorrect place.
            clues.append('Pico')
    if len(clues) == 0:
        return 'Bagels'
# There are no correct digits at all.
    else:
# Sort the clues into alphabetical order so their original order
# doesn't give information away.
        clues.sort()
# Make a single string from the list of string clues.
        return ' '.join(clues)

if __name__ == "__main__":
    main()