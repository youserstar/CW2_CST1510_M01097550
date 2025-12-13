from openai import OpenAI
client = OpenAI(api_key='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')

completion = client.chat.completions.create(
    model='gpt-4o',
    messages=[
        {"role": "system","content":"You are a helpful assistant !"},
        {"role": "user","content":"hello ! what is AI ?"}
    ]
)

print(completion.choices[0].message.content)