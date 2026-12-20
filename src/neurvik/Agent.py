import os
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

class Agent:

    Models = {
                            'free'  :   'nemotron-ultra',
                            'gpt'   :   'gpt-5.5',
                            'claude' :   'claude-opus-5-5'
                            }


    context = {}
    

    def __init__(self,model):
        self.model = model
        self.client = OpenAI(
            api_key=os.getenv("API_KEY"),
            base_url=os.getenv("BASE_URL")
           )

    


    def ask(self,user_input):
        response = self.client.chat.completions.create(
        model=self.model,
        messages=[
            {"role": "user", "content": user_input}
        ]
    )
        answer = response.choices[0].message.content
        print(f"\nAntwort: {answer}\n")
        return answer