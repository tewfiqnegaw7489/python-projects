SYMBOLS = ('ABCDEFGHIJKLMNOPQRSTUVWXYZ')
# message = input('> ').upper()
# response = input('> ')
# key = (len(SYMBOLS)) - 1
# key = int(response)

# encripted = ''
# for symbol in message:
#     if symbol in SYMBOLS:
#         num =  SYMBOLS.find(symbol)
#         num = num + key
#         if num >= len(SYMBOLS):
#             num = num - len (SYMBOLS)
#         encripted = encripted + SYMBOLS[num]
# print(encripted)        
print('enter the message to decript')
message = input('> ').upper()
for key in range(len(SYMBOLS)):
    decripted = ''

    for symbol in message:
        if symbol in SYMBOLS:
            num = SYMBOLS.find(symbol)
            num = num - key
            if num < 0:
                num = num + len(SYMBOLS)
            decripted = decripted + SYMBOLS[num]
        else:
            decripted = decripted + symbol
    print('key#{}: {}'.format(key, decripted))



            



