
import sys
import time
print('enter number greater than 0')
while True:
    number = input('> ').lower()
    if number == 'quit':
                sys.exit() 
    if not number.isdecimal() or number == '0':
        print('enter an integer greater than 0 or Quit')
        continue
    else:
         break
        
n = int(number)
print(n, end='', flush=True)
while n != 1:
    if n % 2 == 0:
        n = n // 2
    else:
        n = 3*n + 1

    print(',' + str(n),end= '', flush=True)
    time.sleep(0.1)
print()             


