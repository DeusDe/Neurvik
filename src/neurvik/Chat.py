from neurvik.Agent import Agent
from neurvik.Formatting import * 

class Chat:
    def __init__ (self):
        model = self.__model_auswahl()
        self.Agent = Agent(model)

    def message(self, user_input):
        self.Agent.ask(user_input)
    
    @staticmethod
    def __model_auswahl():
        counter = 3
        success = False
        Models = Agent.Models
        while success == False:
            user_input = input(f'Bitte wähle ein model:\n\n{formats.list_formater(Models)} \n{formats.user_input}')

            if user_input in Models:
                print(f"Model '{Models[user_input]}' ausgewählt")
                return Models[user_input]
            else:
                return 'ERR'
