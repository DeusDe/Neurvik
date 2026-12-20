
#Farben für die CLI
import os
from pydantic.v1.color import Color
from curses.ascii import isspace
from neurvik.Chat import *
class color():
    # Reset
    RESET = "\033[0m"

    # Texteffekte
    BOLD = "\033[1m"
    DIM = "\033[2m"
    ITALIC = "\033[3m"
    UNDERLINE = "\033[4m"
    BLINK = "\033[5m"
    REVERSE = "\033[7m"
    STRIKETHROUGH = "\033[9m"

    # Standard-Textfarben
    BLACK = "\033[30m"
    RED = "\033[31m"
    GREEN = "\033[32m"
    YELLOW = "\033[33m"
    BLUE = "\033[34m"
    MAGENTA = "\033[35m"
    CYAN = "\033[36m"
    WHITE = "\033[37m"

    # Helle Textfarben
    BRIGHT_BLACK = "\033[90m"
    BRIGHT_RED = "\033[91m"
    BRIGHT_GREEN = "\033[92m"
    BRIGHT_YELLOW = "\033[93m"
    BRIGHT_BLUE = "\033[94m"
    BRIGHT_MAGENTA = "\033[95m"
    BRIGHT_CYAN = "\033[96m"
    BRIGHT_WHITE = "\033[97m"

    # Standard-Hintergrundfarben
    BG_BLACK = "\033[40m"
    BG_RED = "\033[41m"
    BG_GREEN = "\033[42m"
    BG_YELLOW = "\033[43m"
    BG_BLUE = "\033[44m"
    BG_MAGENTA = "\033[45m"
    BG_CYAN = "\033[46m"
    BG_WHITE = "\033[47m"

    # Helle Hintergrundfarben
    BG_BRIGHT_BLACK = "\033[100m"
    BG_BRIGHT_RED = "\033[101m"
    BG_BRIGHT_GREEN = "\033[102m"
    BG_BRIGHT_YELLOW = "\033[103m"
    BG_BRIGHT_BLUE = "\033[104m"
    BG_BRIGHT_MAGENTA = "\033[105m"
    BG_BRIGHT_CYAN = "\033[106m"
    BG_BRIGHT_WHITE = "\033[107m"


#Managed den Gesammten fluss der Commandline
class CLI:

    chat : Chat


    def __init__(self):
        self.commands = self.create_commands()
        self.running = True
        
        
    def loop(self):
        
        print(f'{color.YELLOW}Willkommen, Hab spaß{color.RESET}\n')
        
        self.chat = Chat()
        
        while self.running:
            user_input = self.user_input()
            self.open_command(user_input)
        
        print(f'{color.YELLOW}Bye Bye{color.RESET}\n')
            
            
    def say_error(self,message):
        print(f'{color.RED}{message}{color.RESET}\n')

    def user_input(self):
        return input()

    def exit(self,args):
        self.running = False

    def ask(self,args):
        self.chat.message(args)

    def clear(self,args):
        os.system('cls' if os.name == 'nt' else 'clear')

    def help(self,args):
        for cmd in self.commands.values():
            print(f'{color.GREEN}{color.GREEN}{cmd['NAME']} : {color.RESET}{cmd['DESCRIPTION']}')
        print("\n")

    @staticmethod
    def command_helper(name,method,description='No Description Avaiable',split=True):
        return {
            'NAME' : name,
            'METHOD' : method,
            'DESCRIPTION' : description,
            'SPLIT' : split
        }

    
    def create_commands(self):
        commands = {}
        commands['HELP'] = CLI.command_helper('/help',self.help,'Zeigt eine Liste an Commands')
        commands['EXIT'] = CLI.command_helper('/exit',self.exit,'Schließt die Terminalanwerndung')
        commands['CLEAR'] = CLI.command_helper('/clear',self.clear,'Bereinigt die Konsole')
        commands['ASK'] = CLI.command_helper('>ask',self.ask ,'Fragt die AI den gegebenen Promopt',split=False)
        return commands

    def open_command(self,string:str):
        
        splitted = string.split(' ')
        
        for cmd in self.commands.values():
            if splitted[0].upper() == cmd['NAME'].upper():
                if cmd['SPLIT']:
                    cmd['METHOD'](splitted[1:])
                else:
                    cmd['METHOD'](string.split(' ',1)[1])
                return
        
        
        self.say_error(f"Konnte den Command nicht finden '{splitted[0]}'")
        return
        
       
                    
            
        
