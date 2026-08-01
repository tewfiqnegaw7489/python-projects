import datetime
DAYS = ('Sunday', 'Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday')
MONTHS = ('January', 'February','August', 'September','April', 'May',
           'June', 'July','October', 'November', 'December')
while True:
    print('enter the year for the calander. like 2025')
    response = input('> ')
    if response.isdecimal() and int(response) > 0:
        year = int(response)
        break
    print('please enter numeric year. like 2025')
    continue    
while True:
    print('enter the month for the calander')
    response = input('> ')
    if not response.isdecimal():
        print('pease enter a numeric number like 12')
        continue
    month = int(response)
    if 1 <= month >= 12:
        break
    print('please enter the no (1 - 12)')
    


