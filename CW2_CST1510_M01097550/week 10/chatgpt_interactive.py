from openai import OpenAI

client = OpenAI(api_key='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')

messages = [
    {"role": "system","content":"You are a helpful assistant !"},
]

print("ChatGPT Console Chat (type 'quit' to exit)")
while True:
    user_input = input("You : ")

    if user_input.lower() == 'quit':
        print("Goodbyee !")
        break

    messages.append({"role":"user",	"content":user_input})

    completion = client.chat.completions.create(
        model="gpt-4o",
        messages= messages
    )

    assistant_message = completion.choices[0].message.content
    
    messages.append({"role":"assistant","content": assistant_message})

    print(f'AI{assistant_message}\n')