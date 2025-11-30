from openai import OpenAI
client = OpenAI(api_key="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")

print("ChatGPT Console Chat")
print("Type 'quit' to exit\n")

while True:
    user_input = input("You: ")
    if user_input.lower() == "quit":
        print("Goodbye!")
        break
    response = client.chat.completions.create(
        model="gpt-4o",
        messages=[{"role": "user", "content": user_input}]
    )
    answer = response.choices[0].message.content
    print(f"AI: {answer}\n")

