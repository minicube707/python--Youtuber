import ollama
from ollama import ChatResponse

response: ChatResponse = ollama.chat(
  model="llama3.2:1b",
  messages=[
    {
      'role': 'user',
      'content':  "What is Python?",
    },
  ],
)
print(response['message']['content'])
# or access fields directly from the response object
print(response.message.content)
