from openai import OpenAI
import os 

client = OpenAI (
    api_key = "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"
)

messages = [
    {"role": 'system' , 'content': "you are a helpful python assistant."},
    {"role": 'user' , 'content': "write an explanation of APIs for beginners."}
]

responses = client.chat.completions.create(
    model='gpt-4.1-mini' ,
    messages=messages
)

print(responses.choices[0].message.content)