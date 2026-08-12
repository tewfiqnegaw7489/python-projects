import time
import sys
import sevseg

try:
    while True:
        currenttime = time.localtime()
        hours = str(currenttime.tm_hour % 12)
        if hours == '0':
            hours = '12'
        minutes = str(currenttime.tm_min)
        seconds = str(currenttime.tm_sec)

        hdigits = sevseg.getSevSegStr(hours, 2)
        htoprow, hmiddlerow, hbottomrow = hdigits.splitlines()
        mdigits = sevseg.getSevSegStr(minutes, 2)
        mtoprow, mmiddlerow, mbottomrow = mdigits.splitlines()
        sdigits = sevseg.getSevSegStr(seconds, 2)
        stoprow, smiddlerow, sbottomrow = sdigits.splitlines()
        print('\033[H\033[J', end='')
        print(htoprow    + '     ' + mtoprow    + '     ' + stoprow   )
        print(hmiddlerow + '  *  ' + mmiddlerow + '  *  ' + smiddlerow)
        print(hbottomrow + '  *  ' + mbottomrow + '  *  ' + sbottomrow)
        print()
        # while True:
        #     time.sleep(0.01)
        #     if time.localtime().tm_sec != currenttime.tm_sec:
        #         break
except KeyboardInterrupt:
    sys.exit()
