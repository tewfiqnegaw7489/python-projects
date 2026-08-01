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