from openai import OpenAI

client = OpenAI(api_key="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")

messages = [
    {"role": "system", "content": "You are a helpful assistant."}
]

print("ChatGPT with Memory. Type 'quit' to exit.\n")

while True:
    user_input = input("You: ")

    if user_input.lower() == "quit":
        break
    messages.append({"role": "user", "content": user_input})

    response = client.chat.completions.create(
        model="gpt-4o",
        messages=messages  
    )

    ai_message = response.choices[0].message.content

    messages.append({"role": "assistant", "content": ai_message})

    print(f"AI: {ai_message}\n")
