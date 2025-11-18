from morse import MORSE_CODE_DICT


def message_translator(codec):
    new_message = ''
    message = input(f'What do you want to {codec}? Type below:\n')
    if codec == 'decode':
        for letter in message:
            new_message+=MORSE_CODE_DICT[letter.upper()]+ ' '
    else:
        message = message.split(' ')
        for sign in message:
            for key, value in MORSE_CODE_DICT.items():
                if sign == value:
                    new_message+=key
    print(f'Your message is:\n{new_message}')
    again = input('Do you want to do it again? Type yes/no: ').lower()
    return True if again == 'yes' else False



running = True
print('Welcome to Morse Code Converter!')


while running:
    answer = input('What do you want to do? Type:\ndecode - to decode Morse code\nencode - to hide your message\n'
                   'exit - to exit program:\n')
    if answer.lower() == 'exit':
        running = False
    elif answer.lower() == 'decode' or answer.lower() == 'encode':
        running = message_translator(answer.lower())
    else:
        print("That's a rubbish! Try again!")
print('Thanks for coming! :)')
