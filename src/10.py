
import random
import sys

print('it is japanese traditional dice game ')
japanese_numbers = {1: 'ICHI', 2: 'NI', 3: 'SAN', 4: 'SHI', 5: 'GO', 6: 'RocU'}
print('In this traditional Japanese dice game, two dice are rolled in a bamboo' \
' cup by the dealer sitting on the floor.' \
' The player must guess if thedice total to an even (cho) or odd (han) number.')

purse = 5000
# main loop 
while True:
    #place bet
    print('you have', purse, 'money. how much do you bet? (or QUIT)')
    while True:
        pot = input('> ')
        if pot.upper() == 'QUIT':
            print('thanks for playing')
            sys.exit()
        elif not pot.isdecimal():
            print('please enter a number')
        elif int(pot) > purse:
            print('You do not have enough to make that bet.')
        else:
            pot = int(pot)
            break
    dice1 = random.randint(1, 6)
    dice2 = random.randint(1, 6)      
    print('The dealer swirls the cup and you hear the rattle of dice.')
    print('The dealer slams the cup on the floor, still covering the')
    print('dice and asks for your bet.')
    print()
    print('CHO (even) or HAN (odd)?')
    # players bet
    while True:
        bet = input('> ').upper()
        if bet != 'CHO' and bet != 'HAN':
            print('pleae enter either "CHAN" OR "HAN".')
            continue
        else:
            break
    print('th dealer lift the cup to reveal:')
    print(' ', japanese_numbers[dice1], '--', japanese_numbers[dice2] )
    print('  ', dice1, '--', dice2 )
    rolleseven = (dice1 + dice2) % 2 == 0
    if rolleseven:
        correctbet = 'CHO'
    else:
        correctbet = 'HAN'
    playerwin = bet == correctbet
    if playerwin:
        print('you won;', pot, 'money yeeeeeeeeee')
        purse = purse + pot
        print('the house take 10%')
        purse = purse - (pot // 10 )
    else:
        purse -= pot
        print('you lost hehehehehehehhe')           
    if purse == 0:
        print("you'er broke, you can't play")
        sys.exit()





        

