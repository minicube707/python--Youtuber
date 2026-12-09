import requests
import json

MODEL = "llama3.2:1b"

# Ollama OpenAI-compatible API
url = "http://localhost:11434/v1/chat/completions"

# Define the payload
payload = {
    "model": MODEL,
    "messages": [{"role": "user", "content": "What is Python?"}],
    "stream": True
}

# Send the HTTP POST request
response = requests.post(url, json=payload, stream=True)

# Check the response status
if response.status_code == 200:
    print("Streaming response from Ollama:\n")

    for line in response.iter_lines(decode_unicode=True):

        if line:

            # SSE format: data: {...}
            if line.startswith("data: "):
                data = line[6:]

                # End of stream
                if data == "[DONE]":
                    break

                try:
                    json_data = json.loads(data)

                    # Extract assistant content
                    choices = json_data.get("choices", [])

                    if choices:
                        content = choices[0].get("delta", {}).get("content")

                        if content:
                            print(content, end="", flush=True)

                except json.JSONDecodeError:
                    print(f"\nFailed to parse line: {line}")

    print("\n")

else:
    print(f"Error: {response.status_code}")
    print(response.text)
