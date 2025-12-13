from openai import OpenAI
from dotenv import load_dotenv
import os
load_dotenv

api_key=os.getenv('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')

client = OpenAI(api_key=api_key)

messages = [
    {"role": "system","content":"You are a helpful assistant !"}
]

print('ChatGPT Console Chat (type "quit" to exit)')

while True:
    user_input = input("You : ")

    if user_input.lower() == 'quit':
        print('Goodbye !')
        break

    messages.append({"role":	"user",	"content":	user_input})
				
    completion	= client.chat.completions.create(
        model="gpt-4o",
        messages=messages
	)
				
assistant_message= completion.choices[0].message.content
messages.append({"role":"assistant","content":assistant_message})

print(f'AI{assistant_message}\n')
				