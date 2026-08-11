import sys
import time
# import sevseg


secondsleft = int(input('> '))
try:
    while True:
        print('\n' * 60)
        hours = str(secondsleft // 3600)
        minutes = str((secondsleft % 3600) // 60 )
        seconds = str(secondsleft % 60)
        hdigits = sevseg.getSevSegStr(hours, 2)
        htoprow, hmiddlerow, hbottomrow = hdigits.splitlines()
        mdigits = sevseg.getSevSegStr(minutes, 2)
        mtoprow, mmiddlerow, mbottomrow = mdigits.splitlines()
        sdigits = sevseg.getSevSegStr(seconds, 2)
        stoprow, smiddlerow, sbottomrow = sdigits.splitlines()
        print('\033[H\033[J', end='')
        print(htoprow    + '   ' + mtoprow    + '   ' + stoprow)
        print(hmiddlerow + '   ' + mmiddlerow + '   ' + smiddlerow)
        print(hbottomrow + '   ' + mbottomrow + '   ' + sbottomrow)
        if secondsleft == 0 :
            print()
            print('----boom----,')
            break
        print()
        print('ctrl-c to quit.')
        time.sleep(1)
        secondsleft -= 1
except KeyboardInterrupt:
    print("it's not working? so what")
    sys.exit()
