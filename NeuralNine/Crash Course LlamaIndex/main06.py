from dotenv import load_dotenv

from llama_index.llms.ollama import Ollama
from llama_index.core.llms import ChatMessage, MessageRole

# Load environment variables from the .env file
load_dotenv()


# Configure the Ollama LLM used to generate conversational responses.
# The model runs locally through Ollama, with a low temperature
# for more consistent and predictable answers.
llm = Ollama(
    model="qwen3:4b",
    base_url="http://localhost:11434",
    request_timeout=300.0,
    temperature=0.1,
    additional_kwargs={
        "num_ctx": 4096
    }
)


# Define the conversation history as a list of messages.
# Each message has a role (system, user, or assistant) and its corresponding content.
# This allows the LLM to understand the previous interactions and maintain
# the context of the conversation when generating its next response.
messages = [
    ChatMessage(role=MessageRole.SYSTEM, content="You are a helpful assistant."),
    ChatMessage(role=MessageRole.USER, content="What is the best colour ?"),
    ChatMessage(role=MessageRole.ASSISTANT, content="Obviously it is blue !"),
    ChatMessage(role=MessageRole.USER, content="Why is that ?")
]


# Send the conversation history to the LLM to generate a response.
# The model uses all previous messages to understand the user's question
# and formulate an answer based on the conversational context.
response = llm.chat(messages)

# Extract and display the content of the assistant's response.
print(response.message.content)