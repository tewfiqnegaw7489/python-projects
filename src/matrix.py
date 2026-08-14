import random
import sys
import time
import shutil


max_stream_length = 14
min_stream_length = 6
pause = 0.1
width = shutil.get_terminal_size()[0]
width -= 1
density = 0.02
stream_char = ['0', '1']
print('enter ctrl+c to quit')
time.sleep(1)
print('\033[32m', end='')
try:
    columns = [0] * width
    while True:
        for i in range(width):
            if columns[i] == 0:
                if random.random() <= density:
                    columns[i] = random.randint(min_stream_length, max_stream_length)
            if columns[i] > 0:
                print(random.choice(stream_char), end='')
                columns[i] -= 1
            else:
                print(' ', end='')
        print()
        time.sleep(pause)
        sys.stdout.flush()
except KeyboardInterrupt:
    sys.exit()
