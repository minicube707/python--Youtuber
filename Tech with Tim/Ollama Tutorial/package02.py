from openai import OpenAI

# Initialize the client
client = OpenAI(
    base_url="http://localhost:11434/v1/",
    api_key="ollama"
)

# Send the request
response = client.chat.completions.create(
    model="llama3.2:1b",
    messages=[
        {
            "role": "user",
            "content": "What is Python?"
        }
    ]
)

# Show the answer
print(response.choices[0].message.content)
