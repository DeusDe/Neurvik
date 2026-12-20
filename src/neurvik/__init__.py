from neurvik.chat import *
from neurvik.formating import * 


def main() -> None:
    is_running = True
    
    print(f'{formats.headlines} Wilkommen zu {formats.progrname} {formats.headlines}\n')
    current_chat = Chat()
    
    while is_running:
        user_input = input(f'Bitte geben sie jetzt den Prompt ein:\n\n{formats.user_input}')

        if user_input == 'EXIT':
            is_running = False
            continue

        current_chat.message(user_input)
    
    print("Bis zum nächsten mal\n")

    
